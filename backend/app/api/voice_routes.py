"""
Voice Assistant API Routes
Handles voice conversation management and SLM integration
"""

from datetime import datetime, timezone
from typing import List
from fastapi import APIRouter, HTTPException, Depends
from pymongo import MongoClient
from bson import ObjectId

from models.voice_conversation import (
    VoiceConversationModel, 
    ConversationStartRequest, 
    ConversationSaveRequest,
    MessageModel
)
from app.services.phi3_simple import phi3_simple_service
from app.services.rag import generate_answer, retrieve
from app.services.embeddings import embed_text

router = APIRouter(prefix="/api/voice", tags=["voice"])

# MongoDB connection
client = MongoClient("mongodb://localhost:27017")
db = client["slm_bot"]
conversations_collection = db["voice_conversations"]

# Phi-3 Simple SLM Service
slm_service = phi3_simple_service
slm_service.load_model()

@router.post("/conversation/start")
async def start_conversation(request: ConversationStartRequest):
    """Start a new voice conversation session"""
    try:
        # Create conversation document
        conversation = VoiceConversationModel(
            session_id=request.session_id,
            user_id=request.user_id,
            start_time=request.start_time,
            call_type=request.call_type,
            conversation=[]
        )
        
        # Insert into MongoDB
        result = conversations_collection.insert_one(conversation.model_dump(by_alias=True))
        
        return {
            "success": True,
            "conversation_id": str(result.inserted_id),
            "session_id": request.session_id,
            "message": "Voice conversation started"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start conversation: {str(e)}")

@router.post("/conversation/save")
async def save_conversation(request: ConversationSaveRequest):
    """Save complete voice conversation to MongoDB"""
    try:
        # Update existing conversation
        update_data = {
            "conversation": [msg.model_dump() for msg in request.conversation],
            "end_time": request.end_time,
            "duration": request.duration,
            "metadata": {
                "total_messages": len(request.conversation),
                "user_messages": len([msg for msg in request.conversation if msg.role == "user"]),
                "assistant_messages": len([msg for msg in request.conversation if msg.role == "assistant"])
            }
        }
        
        result = conversations_collection.update_one(
            {"session_id": request.session_id, "user_id": request.user_id},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        return {
            "success": True,
            "session_id": request.session_id,
            "messages_saved": len(request.conversation),
            "message": "Conversation saved successfully"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save conversation: {str(e)}")

@router.post("/chat")
async def process_voice_message(
    message: str,
    session_id: str,
    user_id: str,
    conversation: List[dict] = []
):
    """Process user voice message and generate AI response using RAG system"""
    try:
        # Step 1: Speech-to-Text already done (message parameter)
        print(f"🎤 User said: {message}")
        
        # Step 2: Retrieve relevant knowledge using RAG
        retrieved_knowledge = await retrieve_relevant_knowledge(message)
        print(f"📚 Retrieved {len(retrieved_knowledge)} knowledge items")
        
        # Step 3: Generate response using RAG + SLM
        response_text = await generate_rag_response(
            user_message=message,
            conversation_history=conversation[-3:],  # Last 3 messages for context
            retrieved_knowledge=retrieved_knowledge
        )
        print(f"🤖 AI Response: {response_text}")
        
        # Step 4: Save messages to conversation in real-time
        await save_realtime_messages(
            session_id=session_id,
            user_id=user_id,
            user_message=message,
            ai_response=response_text
        )
        
        return {
            "success": True,
            "response": response_text,
            "session_id": session_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "retrieved_knowledge": len(retrieved_knowledge)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process message: {str(e)}")

@router.get("/conversation/{session_id}")
async def get_conversation(session_id: str):
    """Retrieve conversation by session ID"""
    try:
        conversation = conversations_collection.find_one({"session_id": session_id})
        
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        # Convert ObjectId to string
        conversation["_id"] = str(conversation["_id"])
        
        return {
            "success": True,
            "conversation": conversation
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve conversation: {str(e)}")

@router.get("/conversations/user/{user_id}")
async def get_user_conversations(user_id: str, limit: int = 10):
    """Get all conversations for a user"""
    try:
        conversations = list(
            conversations_collection.find({"user_id": user_id})
            .sort("start_time", -1)
            .limit(limit)
        )
        
        # Convert ObjectIds to strings
        for conv in conversations:
            conv["_id"] = str(conv["_id"])
        
        return {
            "success": True,
            "conversations": conversations,
            "total": len(conversations)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve conversations: {str(e)}")

async def generate_slm_response(context_messages: List[dict]) -> str:
    """Generate response using SLM with conversation context"""
    try:
        # Format context for SLM
        context_text = "\n".join([
            f"{msg['role'].upper()}: {msg['content']}" 
            for msg in context_messages
        ])
        
        # Generate response using Phi-3
        response = await slm_service.generate_response(
            prompt=f"Conversation context:\n{context_text}\n\nAssistant: ",
            max_length=150
        )
        
        return response.strip()
        
    except Exception as e:
        print(f"SLM generation error: {e}")
        return "I understand your message. Let me help you with that."

async def retrieve_relevant_knowledge(query: str, max_results: int = 3):
    """Retrieve relevant knowledge using RAG system"""
    try:
        # Use existing RAG retrieve function
        knowledge_items = await retrieve(query, max_results=max_results)
        
        # Format knowledge items
        formatted_knowledge = []
        for item in knowledge_items:
            formatted_knowledge.append({
                "content": item.get("text", ""),
                "source": item.get("source", "knowledge_base"),
                "score": item.get("score", 0.0)
            })
        
        return formatted_knowledge
        
    except Exception as e:
        print(f"RAG retrieval error: {e}")
        return []

async def generate_rag_response(user_message: str, conversation_history: List[dict], retrieved_knowledge: List[dict]):
    """Generate response using RAG + Phi-3 Mini SLM"""
    try:
        # Format conversation history
        history_text = ""
        if conversation_history:
            history_text = "\n".join([
                f"{msg['role'].upper()}: {msg['message']}" 
                for msg in conversation_history
            ])
            history_text = f"Previous conversation:\n{history_text}\n\n"
        
        # Format retrieved knowledge
        knowledge_text = ""
        if retrieved_knowledge:
            knowledge_text = "Relevant information:\n"
            for i, item in enumerate(retrieved_knowledge, 1):
                knowledge_text += f"{i}. {item['content']}\n"
            knowledge_text += "\n"
        
        # Create enhanced RAG prompt for Phi-3 Mini
        rag_prompt = f"""You are a helpful AI assistant for Adsync Marketing, specializing in digital marketing solutions. Use the provided information to answer the user's question accurately and professionally.

{history_text}{knowledge_text}User Question: {user_message}

Instructions:
- Use the relevant information provided above to answer
- If the information doesn't fully answer the question, say so politely
- Provide a helpful, conversational response
- Keep your answer concise and relevant
- If no relevant information is found, provide general assistance
- Always be helpful and professional

Assistant:"""

        # Generate response using Phi-3 Mini SLM
        response = slm_service.generate_response(
            prompt=rag_prompt,
            max_length=200,
            temperature=0.7,
            do_sample=True,
            top_p=0.9,
            top_k=50
        )
        
        # Fallback to basic RAG if Phi-3 fails
        if not response or len(response.strip()) < 10:
            print("⚠️ Phi-3 Mini response too short, using RAG fallback")
            response = await generate_answer(user_message, retrieved_knowledge)
        
        # Clean up response
        response = response.strip()
        if response.startswith("Assistant:"):
            response = response[10:].strip()
        
        print(f"🤖 Phi-3 Mini Response: {response}")
        return response
        
    except Exception as e:
        print(f"❌ Phi-3 Mini generation error: {e}")
        # Fallback to basic RAG response
        try:
            response = await generate_answer(user_message, retrieved_knowledge)
            return response
        except Exception as fallback_error:
            print(f"❌ RAG fallback also failed: {fallback_error}")
            return "I apologize, but I'm having trouble processing your request right now. Could you please rephrase your question?"

async def save_realtime_messages(session_id: str, user_id: str, user_message: str, ai_response: str):
    """Save messages in real-time during conversation"""
    try:
        user_msg = MessageModel(
            role="user",
            message=user_message,
            timestamp=datetime.now(timezone.utc)
        )
        
        ai_msg = MessageModel(
            role="assistant", 
            message=ai_response,
            timestamp=datetime.now(timezone.utc)
        )
        
        # Append to existing conversation
        conversations_collection.update_one(
            {"session_id": session_id, "user_id": user_id},
            {"$push": {"conversation": {"$each": [user_msg.model_dump(), ai_msg.model_dump()]}}}
        )
        
    except Exception as e:
        print(f"Real-time save error: {e}")  # Log but don't fail the response
