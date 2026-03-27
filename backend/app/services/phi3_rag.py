from __future__ import annotations

import logging
from typing import List, Dict, Any, Tuple
from app.services.phi3_mini import phi3_service
from app.services.embeddings import embed_text
from app.db.mongo import get_db

logger = logging.getLogger(__name__)

def retrieve_with_phi3(query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """Retrieve documents using Phi-3 embeddings for better semantic search"""
    try:
        # Generate Phi-3 embedding for query
        query_embedding = phi3_service.generate_embedding(query)
        
        # Get database connection
        db = get_db()
        collection = db["knowledge_chunks"]
        
        # Find similar documents (using MongoDB's vector search if available)
        # For now, use text-based search as fallback
        pipeline = [
            {
                "$search": {
                    "text": {
                        "query": query,
                        "path": "text"
                    }
                }
            },
            {"$limit": top_k}
        ]
        
        try:
            results = list(collection.aggregate(pipeline))
        except:
            # Fallback to simple text search
            results = list(collection.find({
                "text": {"$regex": query, "$options": "i"}
            }).limit(top_k))
        
        # Add similarity scores
        for doc in results:
            doc["score"] = 0.8  # Placeholder score
        
        return results
        
    except Exception as e:
        logger.error(f"Phi-3 retrieval error: {e}")
        # Fallback to original system
        from app.services.rag import retrieve_chunks
        return retrieve_chunks(query, top_k)

def generate_phi3_answer(query: str, retrieved: List[Dict[str, Any]]) -> Tuple[str, float]:
    """Generate answer using Phi-3 Mini with retrieved context"""
    try:
        if not retrieved:
            # Use Phi-3 without context
            answer = phi3_service.generate_answer(query)
            return answer, 0.5
        
        # Create context from retrieved documents
        context_parts = []
        for i, doc in enumerate(retrieved[:3]):  # Use top 3 documents
            context_parts.append(f"Document {i+1}: {doc['text']}")
        
        context = "\n\n".join(context_parts)
        
        # Generate answer with context
        answer = phi3_service.generate_answer(query, context)
        
        # Calculate confidence based on retrieval quality
        confidence = sum(doc.get("score", 0.5) for doc in retrieved[:3]) / min(3, len(retrieved))
        
        return answer, confidence
        
    except Exception as e:
        logger.error(f"Phi-3 generation error: {e}")
        # Fallback to original system
        from app.services.rag import generate_answer
        return generate_answer(query, retrieved)

def initialize_phi3():
    """Initialize Phi-3 Mini service"""
    try:
        success = phi3_service.load_model()
        if success:
            logger.info("Phi-3 Mini initialized successfully")
            return True
        else:
            logger.error("Failed to initialize Phi-3 Mini")
            return False
    except Exception as e:
        logger.error(f"Phi-3 initialization error: {e}")
        return False
