# Step-by-Step MongoDB Connection Guide

## 🔗 CURRENT STATUS: Your backend is already configured for MongoDB!

### ✅ Configuration Files Ready:
- `backend/app/config.py` - MongoDB settings
- `backend/app/db/mongo.py` - Database connection

---

## 🚀 STEP 1: Install MongoDB

### Windows:
```bash
# Option 1: Download installer
# Visit: https://www.mongodb.com/try/download/community

# Option 2: Use Chocolatey
choco install mongodb

# Option 3: Use Chocolatey (Community Edition)
choco install mongodb-community
```

### macOS:
```bash
# Using Homebrew
brew tap mongodb/brew
brew install mongodb-community
```

### Linux (Ubuntu/Debian):
```bash
# Import public key
wget -qO - https://www.mongodb.org/static/pgp/server-7.0.asc | sudo apt-key add -

# Add repository
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/7.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list

# Install
sudo apt-get update
sudo apt-get install -y mongodb-org
```

---

## 🚀 STEP 2: Start MongoDB Service

### Windows:
```bash
# Start as service
net start MongoDB

# Or run directly (create data directory first)
mkdir C:\data\db
mongod --dbpath "C:\data\db"
```

### macOS:
```bash
# Start service
brew services start mongodb/brew/mongodb-community

# Or run directly
mongod --config /usr/local/etc/mongod.conf
```

### Linux:
```bash
# Start service
sudo systemctl start mongod

# Enable auto-start
sudo systemctl enable mongod
```

---

## 🚀 STEP 3: Create Database and Collections

### Open MongoDB Shell:
```bash
# Windows
mongo

# macOS/Linux
mongosh
```

### Create SLBot Database:
```javascript
// Switch to slmbot database
use slmbot

// Create collections (automatically created when first used)
db.calls.insertOne({
    "created_at": new Date(),
    "messages": [
        {
            "role": "assistant",
            "text": "Database connected successfully!",
            "created_at": new Date()
        }
    ]
})

// Create knowledge collection
db.knowledge.insertOne({
    "source_name": "Test Knowledge",
    "text": "This is a test knowledge entry for SLBot.",
    "created_at": new Date()
})

// Verify collections
show collections

// Show data
db.calls.find().pretty()
db.knowledge.find().pretty()
```

---

## 🚀 STEP 4: Test Backend Connection

### Test Script:
```python
# test_mongodb_connection.py
import sys
sys.path.append('backend')

from app.db.mongo import get_client, get_db

try:
    # Test connection
    client = get_client()
    
    # Ping server
    client.admin.command('ping')
    print("✅ MongoDB connection successful!")
    
    # Get database
    db = get_db()
    print(f"✅ Connected to database: {db.name}")
    
    # List collections
    collections = db.list_collection_names()
    print(f"📁 Collections: {collections}")
    
    # Test insert
    test_doc = {
        "test": "Backend connection test",
        "timestamp": "2024-02-02"
    }
    
    result = db.test_connection.insert_one(test_doc)
    print(f"✅ Test document inserted: {result.inserted_id}")
    
    # Test query
    found = db.test_connection.find_one({"test": "Backend connection test"})
    print(f"✅ Test document retrieved: {found}")
    
    print("\n🎉 Backend is fully connected to MongoDB!")
    
except Exception as e:
    print(f"❌ Connection failed: {e}")
    print("\n🔧 Troubleshooting:")
    print("1. Make sure MongoDB is running")
    print("2. Check if MongoDB is on localhost:27017")
    print("3. Verify firewall isn't blocking connection")
```

---

## 🚀 STEP 5: Update Backend Configuration (if needed)

### Current Configuration (already set):
```python
# backend/app/config.py
class Settings(BaseSettings):
    mongo_uri: str = "mongodb://localhost:27017"  # ✅ Already configured
    mongo_db: str = "slmbot"                      # ✅ Already configured
```

### If you need different settings:
```python
# Option 1: Update config.py directly
mongo_uri: str = "mongodb://username:password@localhost:27017"
mongo_db: str = "your_database_name"

# Option 2: Use environment variables
# Create .env file in backend/
MONGO_URI=mongodb://localhost:27017
MONGO_DB=slmbot
```

---

## 🚀 STEP 6: Start Backend with MongoDB

### Start Backend:
```bash
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### Test API with MongoDB:
```bash
# Test health endpoint
curl http://localhost:8000/health

# Start a call (creates MongoDB document)
curl -X POST http://localhost:8000/api/calls/start \
  -H "Content-Type: application/json" \
  -d '{}'

# Check MongoDB for the call
mongo slmbot
db.calls.find().pretty()
```

---

## 🔍 VERIFICATION CHECKLIST

### ✅ MongoDB Service:
- [ ] MongoDB installed
- [ ] MongoDB service running
- [ ] Listening on localhost:27017

### ✅ Database Setup:
- [ ] slmbot database created
- [ ] calls collection exists
- [ ] knowledge collection exists

### ✅ Backend Connection:
- [ ] Backend can connect to MongoDB
- [ ] API endpoints working
- [ ] Data being saved to MongoDB

---

## 🛠️ TROUBLESHOOTING

### Common Issues:

#### 1. "Connection refused"
```bash
# Solution: Start MongoDB service
net start MongoDB  # Windows
brew services start mongodb/brew/mongodb-community  # macOS
sudo systemctl start mongod  # Linux
```

#### 2. "Authentication failed"
```bash
# Solution: Update connection string or create user
mongo admin
db.createUser({
  user: "slmbot_user",
  pwd: "your_password",
  roles: ["readWrite"]
})
```

#### 3. "Database not found"
```bash
# Solution: Create database and collections
mongo
use slmbot
db.calls.insertOne({"test": true})
```

#### 4. Port conflicts
```bash
# Check what's using port 27017
netstat -ano | findstr :27017  # Windows
lsof -i :27017  # macOS/Linux

# Use different port
mongod --port 27018
# Update config.py: mongo_uri: str = "mongodb://localhost:27018"
```

---

## 🎯 SUCCESS INDICATORS

### ✅ When everything is working:
1. **MongoDB service running** without errors
2. **Backend starts** without database errors
3. **API calls create documents** in MongoDB
4. **Health endpoint returns 200**
5. **Conversation data persists** in MongoDB

### 🎊 Test the full flow:
```bash
# 1. Start MongoDB
# 2. Start backend
# 3. Make API call
curl -X POST http://localhost:8000/api/calls/start -H "Content-Type: application/json" -d '{}'

# 4. Check MongoDB
mongo slmbot
db.calls.find().pretty()

# You should see your call data! 🎉
```

---

## 📊 NEXT STEPS

1. **Install MongoDB** (Step 1-2)
2. **Create database** (Step 3)
3. **Test connection** (Step 4-5)
4. **Start application** (Step 6)
5. **Verify data persistence**

Your SLBot backend is already configured and ready to connect to MongoDB! 🚀
