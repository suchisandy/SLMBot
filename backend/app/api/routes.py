from __future__ import annotations

from datetime import datetime, timezone
import logging

from fastapi import APIRouter, File, HTTPException, UploadFile, Query

from app.api.schemas import (
    CallDetailResponse,
    CallStartResponse,
    KnowledgeIngestResponse,
    KnowledgeIngestTextRequest,
    KnowledgeIngestUrlRequest,
    MessageRequest,
    MessageResponse,
)
from app.config import settings
from app.db.mongo import get_db
from app.services.rag import generate_answer, ingest_text, retrieve
from app.services.intent import detect_intent, detect_sentiment
from app.services.text_extract import extract_text_from_bytes, extract_text_from_url
from app.services.phi3_simple import phi3_simple_service

# Import voice assistant routes
from app.api.voice_routes import router as voice_router

router = APIRouter(prefix="/api")

logger = logging.getLogger(__name__)

# Health check endpoint
@router.get("/health")
async def health():
    """Basic health check"""
    return {"status": "ok"}

# Include voice assistant routes
router.include_router(voice_router)


# Session management to prevent repetition
from typing import Dict, Optional
from datetime import datetime
import uuid

class SessionManager:
    def __init__(self):
        self.sessions: Dict[str, Dict] = {}
    
    def get_session(self, call_id: str) -> Dict:
        if call_id not in self.sessions:
            self.sessions[call_id] = {
                "call_id": call_id,
                "created_at": datetime.utcnow(),
                "last_user_input": None,
                "last_intent": None,
                "last_response": None,
                "turn_count": 0
            }
        return self.sessions[call_id]
    
    def update_turn(self, call_id: str, user_input: str, intent: str, response: str, confidence: float):
        session = self.get_session(call_id)
        if session:
            session["last_user_input"] = user_input
            session["last_intent"] = intent
            session["last_response"] = response
            session["turn_count"] += 1
            session["last_updated"] = datetime.utcnow()
    
    def is_repeat_input(self, call_id: str, user_input: str) -> bool:
        session = self.get_session(call_id)
        if not session:
            return False
        
        # Check if this is a repeat of last input
        last_input = session.get("last_user_input")
        if last_input and user_input.lower().strip() == last_input.lower().strip():
            return True
        
        return False
    
    def get_session_info(self, call_id: str) -> Dict:
        session = self.get_session(call_id)
        if not session:
            return {}
        
        return {
            "call_id": call_id,
            "turn_count": session.get("turn_count", 0),
            "last_input": session.get("last_user_input"),
            "last_intent": session.get("last_intent"),
            "last_response": session.get("last_response")
        }

# Global session manager
session_manager = SessionManager()


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _oid(hex_id: str):
    from bson import ObjectId

    try:
        return ObjectId(hex_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid id")


@router.post("/calls/start", response_model=CallStartResponse)
def start_call():
    db = get_db()
    call_doc = {
        "created_at": _utc_now_iso(),
        "messages": [
            {
                "role": "assistant",
                "text": "Hi there! Thank you for calling Adsync Marketing. I'm your AI assistant. How can I assist you today—whether it's about our digital marketing services, SEO solutions, social media management, or any other questions?",
                "created_at": _utc_now_iso(),
            }
        ],
    }
    call_id = str(db.calls.insert_one(call_doc).inserted_id)
    return CallStartResponse(call_id=call_id)


@router.get("/calls/{call_id}", response_model=CallDetailResponse)
def get_call(call_id: str):
    db = get_db()
    call = db.calls.find_one({"_id": _oid(call_id)})
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")
    return CallDetailResponse(
        call_id=str(call["_id"]),
        messages=call.get("messages", []),
        created_at=call.get("created_at"),
    )


@router.post("/calls/{call_id}/message", response_model=MessageResponse)
def post_message(call_id: str, payload: MessageRequest):
    db = get_db()
    call = db.calls.find_one({"_id": _oid(call_id)})
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")

    user_text = payload.text.strip()
    
    # DEBUG: Print raw input to identify repetition
    print(f"[DEBUG] RAW USER INPUT: '{user_text}'")
    print(f"[DEBUG] SESSION ID: {call_id}")
    
    # Check for repeat input using session manager
    if session_manager.is_repeat_input(call_id, user_text):
        print(f"[DEBUG] REPEAT DETECTED: Same as last input")
        return MessageResponse(
            call_id=call_id,
            answer="I notice you asked that before. Could you ask something different?",
            intent="repeat_detected",
            sentiment="neutral",
            confidence=1.0,
            escalation=False,
            sources=[]
        )
    
    print(f"[DEBUG] NEW INPUT: Processing new question")
    
    # Load Phi-3 Mini if not already loaded
    phi3_simple_service.load_model()
    
    # Generate response using Phi-3 Mini directly
    answer = phi3_simple_service.generate_response(user_text)
    
    # High confidence for Phi-3 responses
    confidence = 0.9
    
    # Detect intent and sentiment
    intent = detect_intent(user_text)
    sentiment = detect_sentiment(user_text)
    
    # Determine escalation (only escalate if human explicitly requested)
    escalation = "human" in user_text.lower()
    
    print(f"[DEBUG] Using Phi-3 Simple Service with Adsync Marketing knowledge")
    print(f"[DEBUG] INTENT: {intent}")
    print(f"[DEBUG] CONFIDENCE: {confidence}")
    
    retrieved = []  # No retrieval needed for Phi-3 service
    
    # Debug logging
    print(f"Query: '{user_text}'")
    print(f"Using Phi-3 Simple Service with Adsync Marketing knowledge")
    print(f"Confidence: {confidence}")
    print(f"Escalation: {escalation}")

    if sentiment == "negative" and escalation is False:
        # simple empathetic tone switch
        answer = f"I understand your concern. {answer}"

    # Apply escalation override BEFORE saving
    if escalation:
        answer = "I may not be fully confident about that. Could you rephrase, or would you like a human agent?"

    # store conversation + retrieval log
    db.calls.update_one(
        {"_id": _oid(call_id)},
        {
            "$push": {
                "messages": {
                    "role": "user",
                    "text": user_text,
                    "created_at": _utc_now_iso(),
                    "meta": {
                        "intent": intent,
                        "sentiment": sentiment,
                        "confidence": confidence,
                        "escalation": escalation,
                        "sources": retrieved,
                    },
                }
            }
        },
    )

    db.calls.update_one(
        {"_id": _oid(call_id)},
        {
            "$push": {
                "messages": {
                    "role": "assistant",
                    "text": answer,
                    "created_at": _utc_now_iso(),
                }
            }
        },
    )

    # Update session BEFORE processing to fix repeat detection timing
    session_manager.update_turn(call_id, user_text, intent, answer, confidence)
    print(f"[DEBUG] SESSION UPDATED: {session_manager.get_session_info(call_id)}")

    return MessageResponse(
        call_id=call_id,
        answer=answer,
        intent=intent,
        sentiment=sentiment,
        confidence=confidence,
        escalation=escalation,
        sources=retrieved,
    )


@router.post("/knowledge/ingest/text", response_model=KnowledgeIngestResponse)
def ingest_knowledge_text(payload: KnowledgeIngestTextRequest):
    source_id, chunks = ingest_text(payload.source_name, payload.text)
    return KnowledgeIngestResponse(source_id=source_id, chunks_ingested=chunks)


@router.post("/knowledge/ingest/url", response_model=KnowledgeIngestResponse)
def ingest_knowledge_url(payload: KnowledgeIngestUrlRequest):
    text = extract_text_from_url(payload.url)
    source_id, chunks = ingest_text(payload.source_name, text)
    return KnowledgeIngestResponse(source_id=source_id, chunks_ingested=chunks)


@router.post("/knowledge/ingest/file", response_model=KnowledgeIngestResponse)
def ingest_knowledge_file(file: UploadFile = File(...)):
    text = extract_text_from_bytes(file.file.read())
    source_id, chunks = ingest_text(file.filename, text)
    return KnowledgeIngestResponse(source_id=source_id, chunks_ingested=chunks)

@router.get("/call-logs")
def get_call_logs(limit: int = Query(default=10, description="Number of recent calls to retrieve")):
    """Get recent call logs - only shows real conversations with user-bot interaction"""
    try:
        db = get_db()
        calls_collection = db["calls"]
        
        # Get recent calls with actual conversations (at least 2 messages: user + assistant)
        calls = calls_collection.find({
            "messages.1": {"$exists": True}  # At least 2 messages (index 1 exists)
        }).sort("created_at", -1).limit(limit)
        
        call_logs = []
        for call in calls:
            messages = call.get("messages", [])
            if len(messages) >= 2:  # Only show calls with actual conversation
                first_message = messages[0]
                last_message = messages[-1]
                
                # Calculate duration
                start_time = first_message.get("timestamp", call.get("created_at"))
                end_time = last_message.get("timestamp", start_time)
                
                try:
                    from datetime import datetime
                    if isinstance(start_time, str):
                        start_dt = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
                    else:
                        start_dt = start_time
                    
                    if isinstance(end_time, str):
                        end_dt = datetime.fromisoformat(end_time.replace('Z', '+00:00'))
                    else:
                        end_dt = end_time
                    
                    duration = (end_dt - start_dt).total_seconds()
                except:
                    duration = 0
                
                # Determine status based on actual conversation
                status = "completed"
                if duration < 10:
                    status = "brief"
                elif len(messages) < 4:  # Short conversation
                    status = "brief"
                
                # Count user messages
                user_messages = [msg for msg in messages if msg.get("role") == "user"]
                assistant_messages = [msg for msg in messages if msg.get("role") == "assistant"]
                
                call_logs.append({
                    "call_id": str(call["_id"]),
                    "phone": f"User-{str(call['_id'])[:8]}",  # More realistic phone format
                    "status": status,
                    "duration": int(duration),
                    "start_time": start_time,
                    "message_count": len(messages),
                    "user_messages": len(user_messages),
                    "assistant_messages": len(assistant_messages),
                    "created_at": call.get("created_at"),
                    "messages": messages  # Include full messages for admin
                })
        
        return call_logs
        
    except Exception as e:
        logger.error(f"Error fetching call logs: {e}")
        return []

@router.get("/conversation/history")
def get_conversation_history(userId: str = Query(default="admin"), limit: int = Query(default=10, description="Number of conversations to retrieve")):
    """Get conversation history for admin dashboard"""
    try:
        db = get_db()
        calls_collection = db["calls"]
        
        # Get conversations with messages
        calls = calls_collection.find({
            "messages.1": {"$exists": True}  # At least 2 messages
        }).sort("created_at", -1).limit(limit)
        
        conversations = []
        for call in calls:
            messages = call.get("messages", [])
            if len(messages) >= 2:
                first_message = messages[0]
                last_message = messages[-1]
                
                # Calculate duration from first user message to last assistant message
                start_time = None
                end_time = None
                
                for i, msg in enumerate(messages):
                    msg_time = msg.get("timestamp")
                    if msg_time:
                        if msg.get("role") == "user" and (start_time is None):
                            start_time = msg_time
                        elif msg.get("role") == "assistant" and (end_time is None):
                            end_time = msg_time
                
                if start_time and end_time:
                    try:
                        from datetime import datetime
                        if isinstance(start_time, str):
                            start_dt = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
                        else:
                            start_dt = start_time
                        
                        if isinstance(end_time, str):
                            end_dt = datetime.fromisoformat(end_time.replace('Z', '+00:00'))
                        else:
                            end_dt = end_time
                        
                        duration = (end_dt - start_dt).total_seconds()
                    except:
                        duration = 0
                else:
                    duration = 0
                
                # Determine status
                status = "completed"
                if any(msg.get("role") == "user" and "goodbye" in msg.get("text", "").lower() for msg in messages):
                    status = "completed"
                elif duration < 60:
                    status = "brief"
                elif len(messages) < 4:
                    status = "brief"
                else:
                    status = "active"
                
                conversations.append({
                    "call_id": str(call["_id"]),
                    "start_time": start_time,
                    "duration": int(duration),
                    "message_count": len(messages),
                    "status": status,
                    "messages": messages  # Full message history for admin
                })
        
        return {"conversations": conversations}
        
    except Exception as e:
        logger.error(f"Error fetching conversation history: {e}")
        return {"conversations": []}


# Add missing endpoints
@router.post("/calls/{call_id}/end")
async def end_call(call_id: str):
    """End a call session"""
    try:
        db = get_db()
        result = db.calls.update_one(
            {"_id": _oid(call_id)},
            {"$set": {"status": "ended", "ended_at": datetime.now(timezone.utc)}}
        )
        if result.modified_count:
            return {"status": "ended", "call_id": call_id}
        else:
            return {"status": "not_found", "call_id": call_id}
    except Exception as e:
        logger.error(f"Error ending call: {e}")
        return {"status": "error", "message": str(e)}


@router.get("/call-center/analytics/dashboard")
async def get_dashboard_analytics():
    """Get call center analytics dashboard data"""
    try:
        db = get_db()
        
        # Get basic stats
        total_calls = db.calls.count_documents({})
        active_calls = db.calls.count_documents({"status": "active"})
        completed_calls = db.calls.count_documents({"status": "completed"})
        
        # Get recent calls
        recent_calls = list(db.calls.find().sort("created_at", -1).limit(10))
        
        return {
            "stats": {
                "total_calls": total_calls,
                "active_calls": active_calls,
                "completed_calls": completed_calls
            },
            "recent_calls": [
                {
                    "call_id": str(call["_id"]),
                    "status": call.get("status", "unknown"),
                    "created_at": call.get("created_at"),
                    "message_count": len(call.get("messages", []))
                }
                for call in recent_calls
            ]
        }
    except Exception as e:
        logger.error(f"Error fetching dashboard analytics: {e}")
        return {"stats": {"total_calls": 0, "active_calls": 0, "completed_calls": 0}, "recent_calls": []}


# Additional missing routes for frontend compatibility
@router.post("/chat")
async def chat(request: MessageRequest):
    """Simple chat endpoint"""
    try:
        # Use Phi-3 service for response
        phi3_simple_service.load_model()
        answer = phi3_simple_service.generate_response(request.text)
        
        return {"response": answer}
    except Exception as e:
        logger.error(f"Chat error: {e}")
        return {"response": "I'm sorry, I encountered an error. Please try again."}


@router.post("/conversation/start")
async def start_conversation():
    """Start a new conversation"""
    try:
        import uuid
        conversation_id = str(uuid.uuid4())
        return {"status": "started", "conversation_id": conversation_id}
    except Exception as e:
        logger.error(f"Start conversation error: {e}")
        return {"status": "error", "message": str(e)}


@router.post("/conversation/save")
async def save_conversation(request: dict):
    """Save conversation data"""
    try:
        db = get_db()
        # Store conversation in database
        db.conversations.insert_one(request)
        return {"status": "saved"}
    except Exception as e:
        logger.error(f"Save conversation error: {e}")
        return {"status": "error", "message": str(e)}


@router.get("/conversation/history")
async def get_conversation_history():
    """Get conversation history"""
    try:
        db = get_db()
        conversations = list(db.conversations.find().sort("created_at", -1).limit(50))
        return conversations
    except Exception as e:
        logger.error(f"Get history error: {e}")
        return []


@router.get("/calls/logs")
async def get_call_logs():
    """Get call logs"""
    try:
        db = get_db()
        calls = list(db.calls.find().sort("created_at", -1).limit(50))
        return calls
    except Exception as e:
        logger.error(f"Get call logs error: {e}")
        return []
