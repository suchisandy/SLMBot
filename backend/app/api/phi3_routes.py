from __future__ import annotations

import logging
from fastapi import APIRouter, HTTPException
from app.api.schemas import MessageResponse
from app.services.phi3_rag import generate_phi3_answer, retrieve_with_phi3
from app.services.intent import detect_intent, detect_sentiment
from app.db.mongo import get_db

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/message-phi3", response_model=MessageResponse)
async def process_message_with_phi3(call_id: str, request: MessageRequest):
    """Process message using Phi-3 Mini for better responses"""
    try:
        # Retrieve relevant documents using Phi-3
        retrieved = retrieve_with_phi3(request.text, settings.top_k)
        
        # Generate answer using Phi-3 Mini
        answer, confidence = generate_phi3_answer(request.text, retrieved)
        
        # Detect intent and sentiment
        intent = detect_intent(request.text)
        sentiment = detect_sentiment(request.text)
        
        # Store conversation
        db = get_db()
        db["calls"].update_one(
            {"call_id": call_id},
            {
                "$push": {
                    "messages": {
                        "role": "user",
                        "text": request.text,
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                    }
                }
            },
        )
        
        db["calls"].update_one(
            {"call_id": call_id},
            {
                "$push": {
                    "messages": {
                        "role": "assistant",
                        "text": answer,
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                        "intent": intent,
                        "confidence": confidence,
                        "sources": retrieved,
                    }
                }
            },
        )
        
        return MessageResponse(
            call_id=call_id,
            answer=answer,
            intent=intent,
            confidence=confidence,
            sentiment=sentiment,
            escalation=False,
            sources=retrieved,
        )
        
    except Exception as e:
        logger.error(f"Phi-3 message processing error: {e}")
        # Fallback to original system
        from app.api.routes import process_message
        return await process_message(call_id, request)
