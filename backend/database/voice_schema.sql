-- MongoDB Schema for Voice Assistant Conversations
-- This file defines the structure for voice conversation storage

-- Voice Conversations Collection Structure
{
  "_id": ObjectId("..."),
  "session_id": "session_1234567890_abc123",
  "user_id": "user_1234567890",
  "conversation": [
    {
      "role": "assistant",
      "message": "Hello, how can I help you today?",
      "timestamp": "2024-01-15T10:30:00.000Z",
      "audio_metadata": {
        "duration": 2.5,
        "confidence": 0.95,
        "audio_file": "greeting_123456.wav"
      }
    },
    {
      "role": "user", 
      "message": "I need help with my account",
      "timestamp": "2024-01-15T10:30:15.000Z",
      "audio_metadata": {
        "duration": 3.2,
        "confidence": 0.88,
        "audio_file": "user_123457.wav"
      }
    },
    {
      "role": "assistant",
      "message": "I'd be happy to help you with your account. What specific issue are you experiencing?",
      "timestamp": "2024-01-15T10:30:20.000Z",
      "audio_metadata": {
        "duration": 4.1,
        "confidence": 0.92,
        "audio_file": "response_123458.wav"
      }
    }
  ],
  "start_time": "2024-01-15T10:30:00.000Z",
  "end_time": "2024-01-15T10:35:30.000Z",
  "call_type": "voice",
  "duration": 330,
  "metadata": {
    "total_messages": 15,
    "user_messages": 7,
    "assistant_messages": 8,
    "average_response_time": 2.3,
    "language": "en-US",
    "device": "web",
    "browser": "Chrome"
  }
}

-- Indexes for Performance
db.voice_conversations.createIndex({ "session_id": 1, "user_id": 1 })
db.voice_conversations.createIndex({ "user_id": 1, "start_time": -1 })
db.voice_conversations.createIndex({ "start_time": -1 })
db.voice_conversations.createIndex({ "end_time": -1 })

-- Example Queries

-- Get conversation by session ID
db.voice_conversations.findOne({ "session_id": "session_1234567890_abc123" })

-- Get all conversations for a user (most recent first)
db.voice_conversations.find({ "user_id": "user_1234567890" }).sort({ "start_time": -1 })

-- Get conversations within date range
db.voice_conversations.find({
  "start_time": { 
    "$gte": ISODate("2024-01-01T00:00:00.000Z"),
    "$lte": ISODate("2024-01-31T23:59:59.999Z")
  }
})

-- Get conversation statistics
db.voice_conversations.aggregate([
  {
    "$group": {
      "_id": "$user_id",
      "total_conversations": { "$sum": 1 },
      "avg_duration": { "$avg": "$duration" },
      "total_messages": { "$sum": "$metadata.total_messages" }
    }
  }
])

-- Search conversations by message content
db.voice_conversations.find({
  "conversation.message": { "$regex": "account", "$options": "i" }
})
