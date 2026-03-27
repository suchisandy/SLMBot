from __future__ import annotations

import logging
from fastapi import APIRouter, HTTPException
from app.api.schemas import MessageResponse, MessageRequest
from app.services.phi3_simple import phi3_simple_service
from app.services.rag import retrieve
from app.services.intent import detect_intent, detect_sentiment
from app.db.mongo import get_db
from bson import ObjectId as _oid

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api")

@router.post("/calls/{call_id}/message-phi3", response_model=MessageResponse)
async def process_message_with_phi3(call_id: str, request: MessageRequest):
    """Process message using Phi-3 Mini SLM with Adsync Marketing knowledge and conversation context"""
    try:
        # Load Phi-3 Mini if not already loaded
        phi3_simple_service.load_model()
        
        # Get conversation context for better responses
        db = get_db()
        call = db.calls.find_one({"_id": _oid(call_id)})
        conversation_context = call.get("messages", []) if call else []
        
        # Generate response using Phi-3 Mini with conversation context
        answer = phi3_simple_service.generate_response(request.text, conversation_context=conversation_context)
        
        # High confidence for Phi-3 responses
        confidence = 0.9
        
        # Detect intent and sentiment
        intent = detect_intent(request.text)
        sentiment = detect_sentiment(request.text)
        
        # Determine escalation (only escalate if human explicitly requested)
        escalation = "human" in request.text.lower()
        
        print(f"[DEBUG] Using Phi-3 Simple Service with Adsync Marketing knowledge and conversation context")
        print(f"[DEBUG] INTENT: {intent}")
        print(f"[DEBUG] CONFIDENCE: {confidence}")
        
        # Initialize empty sources list for Phi-3 Simple Service
        retrieved = []
        
        # Store conversation
        from datetime import datetime, timezone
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
        logger.error(f"Enhanced message processing error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
