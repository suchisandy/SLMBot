from __future__ import annotations

import math
import time
from datetime import datetime, timezone
from typing import List, Dict, Any

from app.db.mongo import get_db
from app.services.phi3_local import Phi3MiniLocal


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def chunk_text(text: str, *, max_chars: int = 900, overlap: int = 120) -> list[str]:
    t = "\n".join([ln.strip() for ln in text.splitlines()])
    t = " ".join(t.split())
    if not t:
        return []

    chunks: list[str] = []
    start = 0
    while start < len(t):
        end = min(len(t), start + max_chars)
        chunks.append(t[start:end])
        if end == len(t):
            break
        start = max(0, end - overlap)
    return chunks


def ingest_text(source_name: str, text: str) -> tuple[str, int]:
    from app.services.phi3_local import Phi3MiniLocal
    
    db = get_db()

    source_doc = {
        "source_name": source_name,
        "created_at": _utc_now_iso(),
        "updated_at": _utc_now_iso(),
        "version": int(time.time()),
    }
    source_id = str(db.knowledge_sources.insert_one(source_doc).inserted_id)

    chunks = chunk_text(text)
    chunk_docs = []
    phi3_service = Phi3MiniLocal()
    
    for idx, ch in enumerate(chunks):
        # Use local embedding service
        vec = phi3_service.generate_embedding(ch)
        chunk_docs.append(
            {
                "source_id": source_id,
                "source_name": source_name,
                "text": ch,
                "metadata": {"chunk_index": idx},
            }
        )
    
    # Insert chunks with local embeddings
    db.knowledge_chunks.insert_many(chunk_docs)
    
    print(f" Ingested {len(chunk_docs)} chunks from {source_name}")
    return source_id, len(chunk_docs)


def _dot(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def retrieve(query: str, *, top_k: int) -> list[dict]:
    """Retrieve documents using local embeddings"""
    from app.services.phi3_local import Phi3MiniLocal
    
    db = get_db()
    phi3_service = Phi3MiniLocal()
    q = phi3_service.generate_embedding(query)
    
    # Simple brute-force search in Mongo (works for small/medium KB; replace with Atlas Vector Search for scale)
    docs = list(db.knowledge_chunks.find({}, {"text": 1, "source_name": 1, "source_id": 1, "embedding": 1}))
    scored: list[tuple[float, dict]] = []
    for d in docs:
        emb = d.get("embedding", [])
        if not emb:
            continue
        score = _dot(q, emb)
        scored.append((float(score), d))
    scored.sort(key=lambda x: x[0], reverse=True)
    results: list[dict] = []
    for score, d in scored[:top_k]:
        results.append(
            {
                "score": score,
                "text": d.get("text", ""),
                "source_name": d.get("source_name", ""),
                "source_id": str(d.get("source_id", "")),
            }
        )
    return results


def generate_answer(query: str, retrieved: list[dict]) -> tuple[str, float]:
    """Generate answer using local Phi-3 service and retrieved knowledge"""
    try:
        # Initialize local Phi-3 service
        phi3_service = Phi3MiniLocal()
        phi3_service.load_model()
        
        if not retrieved:
            # Use Phi-3 to generate response when no knowledge found
            context = []
            response = phi3_service.generate_response(query, context)
            confidence = 0.7  # Moderate confidence for generated responses
            return response, confidence
        
        # Extract context from retrieved documents
        context_texts = [item.get("text", "") for item in retrieved[:3]]  # Use top 3 results
        
        # Create enhanced prompt with context
        if context_texts:
            context_str = "\n".join([f"Context: {text}" for text in context_texts])
            enhanced_prompt = f"Based on the following context:\n{context_str}\n\nQuestion: {query}\n\nAnswer:"
        else:
            enhanced_prompt = f"Question: {query}\n\nAnswer:"
        
        # Generate response using Phi-3
        response = phi3_service.generate_response(enhanced_prompt, context_texts)
        
        # Calculate confidence based on retrieval and response quality
        if retrieved:
            base_confidence = float(retrieved[0].get("score", 0.0))
            # Boost confidence if we have good retrieval
            confidence = min(base_confidence + 0.2, 0.9)
        else:
            confidence = 0.6  # Moderate confidence for pure generation
        
        return response, confidence
        
    except Exception as e:
        logger.error(f"Answer generation error: {e}")
        return "I apologize, but I encountered an error generating a response.", 0.0


def clear_knowledge() -> None:
    """Delete all knowledge sources and chunks."""
    db = get_db()
    db.knowledge_sources.delete_many({})
    db.knowledge_chunks.delete_many({})
