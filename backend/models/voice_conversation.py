"""
MongoDB Schema for Voice Assistant Conversations
"""

from datetime import datetime, timezone
from typing import List, Optional
from pydantic import BaseModel, Field
from bson import ObjectId

class MessageModel(BaseModel):
    """Individual message in conversation"""
    role: str = Field(..., description="User or assistant")
    message: str = Field(..., description="Message content")
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    audio_metadata: Optional[dict] = Field(None, description="Optional audio metadata")

class VoiceConversationModel(BaseModel):
    """Complete voice conversation schema"""
    id: Optional[str] = Field(None, alias="_id")
    session_id: str = Field(..., description="Unique session identifier")
    user_id: str = Field(..., description="User identifier")
    conversation: List[MessageModel] = Field(default_factory=list, description="Conversation messages")
    start_time: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    end_time: Optional[datetime] = Field(None, description="Call end time")
    call_type: str = Field(default="voice", description="Type of call")
    duration: Optional[int] = Field(None, description="Call duration in seconds")
    metadata: Optional[dict] = Field(None, description="Additional metadata")

    class Config:
        populate_by_name = True
        json_encoders = {
            ObjectId: str,
            datetime: lambda v: v.isoformat()
        }

class ConversationStartRequest(BaseModel):
    """Request to start conversation"""
    session_id: str
    user_id: str
    start_time: datetime
    call_type: str = "voice"

class ConversationSaveRequest(BaseModel):
    """Request to save complete conversation"""
    session_id: str
    user_id: str
    conversation: List[MessageModel]
    end_time: datetime
    call_type: str = "voice"
    duration: Optional[int] = None
