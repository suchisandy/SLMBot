# MongoDB Integration Guide for SLMBot

## 🗄️ MongoDB Setup Steps

### 1. Install MongoDB Locally

#### Windows:
```bash
# Download and install MongoDB Community Server
# Visit: https://www.mongodb.com/try/download/community
# Or use Chocolatey:
choco install mongodb
```

#### macOS:
```bash
# Using Homebrew
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb/brew/mongodb-community
```

#### Linux:
```bash
# Ubuntu/Debian
sudo apt-get install -y mongodb
sudo systemctl start mongodb
sudo systemctl enable mongodb
```

### 2. Start MongoDB Service

#### Windows:
```bash
# Start MongoDB service
net start MongoDB

# Or run directly
mongod --dbpath "C:\data\db"
```

#### macOS/Linux:
```bash
# Start service
brew services start mongodb/brew/mongodb-community
# or
sudo systemctl start mongodb
```

### 3. Create Database and Collections

```javascript
// Connect to MongoDB shell
mongo

// Create and use slmbot database
use slmbot

// Create collections
db.createCollection("calls")
db.createCollection("knowledge")
db.createCollection("sessions")

// Insert sample data
db.calls.insertOne({
    "created_at": new Date(),
    "messages": [
        {
            "role": "assistant",
            "text": "Hello! Welcome to SLMBot.",
            "created_at": new Date()
        }
    ]
})

// Verify data
db.calls.find().pretty()
```

### 4. Configure SLBot to Use Your MongoDB

#### Update Backend Configuration:

```python
# backend/app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Update to your local MongoDB
    mongo_uri: str = "mongodb://localhost:27017"
    mongo_db: str = "slmbot"
    
    # Other settings remain the same
    cors_origins: str = "http://localhost:8080"
    top_k: int = 5
    low_confidence_threshold: float = 0.35

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
```

#### Or create .env file:

```bash
# backend/.env
MONGO_URI=mongodb://localhost:27017
MONGO_DB=slmbot
CORS_ORIGINS=http://localhost:8080
```

### 5. Test MongoDB Connection

```python
# Test script: test_mongodb.py
from pymongo import MongoClient

try:
    # Connect to MongoDB
    client = MongoClient('mongodb://localhost:27017')
    
    # Test connection
    client.admin.command('ping')
    print("✅ MongoDB connection successful!")
    
    # Access slmbot database
    db = client['slmbot']
    
    # List collections
    collections = db.list_collection_names()
    print(f"📁 Collections: {collections}")
    
    # Insert test data
    test_doc = {
        "test": "MongoDB integration",
        "timestamp": datetime.datetime.now()
    }
    
    db.test_collection.insert_one(test_doc)
    print("✅ Test data inserted successfully!")
    
    # Query test data
    result = db.test_collection.find_one({"test": "MongoDB integration"})
    print(f"📄 Retrieved: {result}")
    
except Exception as e:
    print(f"❌ MongoDB connection failed: {e}")
```

### 6. Migrate Existing Data (Optional)

```python
# migrate_data.py - Migrate from existing data
import pymongo
from datetime import datetime

client = MongoClient('mongodb://localhost:27017')
db = client['slmbot']

# Sample knowledge data
knowledge_data = [
    {
        "source_name": "Business Services",
        "text": "We offer digital marketing services including SEO, social media, and content creation.",
        "created_at": datetime.now()
    },
    {
        "source_name": "Contact Info", 
        "text": "Contact us at 555-0123 or email info@slmbot.com for more information.",
        "created_at": datetime.now()
    }
]

# Insert knowledge data
db.knowledge.insert_many(knowledge_data)
print("✅ Knowledge data migrated!")

# Create indexes for better performance
db.calls.create_index("created_at")
db.knowledge.create_index("source_name")
print("✅ Database indexes created!")
```

### 7. Verify Integration

```bash
# Start MongoDB
mongod

# Start SLBot backend
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000

# Test API endpoints
curl http://localhost:8000/health

# Start a call and check MongoDB
mongo slmbot
db.calls.find().pretty()
```

## 🔍 MongoDB Data Structure

### Calls Collection:
```javascript
{
  "_id": ObjectId("..."),
  "created_at": ISODate("2024-01-30T12:00:00Z"),
  "messages": [
    {
      "role": "user",
      "text": "What services do you offer?",
      "created_at": ISODate("2024-01-30T12:01:00Z"),
      "meta": {
        "intent": "services",
        "sentiment": "neutral", 
        "confidence": 0.85,
        "escalation": false
      }
    },
    {
      "role": "assistant",
      "text": "We offer comprehensive digital marketing services...",
      "created_at": ISODate("2024-01-30T12:01:05Z")
    }
  ]
}
```

### Knowledge Collection:
```javascript
{
  "_id": ObjectId("..."),
  "source_name": "Business Q&A",
  "text": "Question: What services do you offer? Answer: We offer...",
  "created_at": ISODate("2024-01-30T12:00:00Z"),
  "embedding": [0.1, 0.2, 0.3, ...] // Vector embedding
}
```

## 🛠️ MongoDB Management Tools

### MongoDB Compass (GUI):
- Download: https://www.mongodb.com/try/download/compass
- Connect to: `mongodb://localhost:27017`
- Database: `slmbot`

### MongoDB Shell Commands:
```bash
# Connect
mongo slmbot

# Show collections
show collections

# Query calls
db.calls.find().limit(5).pretty()

# Count documents
db.calls.countDocuments()

# Create index
db.calls.createIndex({"created_at": 1})

# Drop collection
db.knowledge.drop()
```

## 🚀 Benefits of Local MongoDB

1. **Full Control**: Complete ownership of your data
2. **No External Dependencies**: Works offline
3. **Custom Configuration**: Optimize for your needs
4. **Data Persistence**: Permanent storage
5. **Scalability**: Easy to scale and backup
6. **Advanced Queries**: Complex data operations

## 📊 Monitoring MongoDB

```bash
# Check MongoDB status
mongostat

# Monitor database operations
mongotop

# Check database stats
mongo slmbot --eval "db.stats()"

# Check collection stats
mongo slmbot --eval "db.calls.stats()"
```

## 🔒 Security Considerations

1. **Enable Authentication**:
```bash
# Create admin user
mongo admin
db.createUser({
  user: "admin",
  pwd: "your_password",
  roles: ["userAdminAnyDatabase", "dbAdminAnyDatabase"]
})
```

2. **Update Connection String**:
```python
mongo_uri: str = "mongodb://admin:your_password@localhost:27017/slmbot?authSource=admin"
```

3. **Network Security**: Bind to localhost only
4. **Regular Backups**: Schedule automated backups

## 🎯 Next Steps

1. Install MongoDB locally
2. Create slmbot database
3. Update backend configuration
4. Test the integration
5. Migrate existing data if needed
6. Set up monitoring and backups

Your SLBot will now have persistent storage with full control over your data!
