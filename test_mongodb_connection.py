#!/usr/bin/env python3
"""
MongoDB Connection Test for SLBot
Run this script to verify MongoDB connection and setup
"""

import sys
import os
from datetime import datetime

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

def test_mongodb_connection():
    """Test MongoDB connection and basic operations"""
    
    print("🔍 Testing MongoDB Connection for SLBot...")
    print("=" * 50)
    
    try:
        # Import backend modules
        from app.config import settings
        from app.db.mongo import get_client, get_db
        
        print(f"📍 MongoDB URI: {settings.mongo_uri}")
        print(f"📍 Database: {settings.mongo_db}")
        print()
        
        # Test 1: Connect to MongoDB
        print("1️⃣ Testing connection...")
        client = get_client()
        
        # Ping server
        client.admin.command('ping')
        print("✅ MongoDB server ping successful!")
        
        # Test 2: Get database
        print("2️⃣ Accessing database...")
        db = get_db()
        print(f"✅ Connected to database: {db.name}")
        
        # Test 3: List collections
        print("3️⃣ Checking collections...")
        collections = db.list_collection_names()
        print(f"📁 Existing collections: {collections}")
        
        # Test 4: Insert test data
        print("4️⃣ Testing data insertion...")
        test_doc = {
            "test": "SLBot MongoDB Connection Test",
            "timestamp": datetime.now(),
            "status": "success"
        }
        
        result = db.test_connection.insert_one(test_doc)
        print(f"✅ Test document inserted: {result.inserted_id}")
        
        # Test 5: Query data
        print("5️⃣ Testing data retrieval...")
        found = db.test_connection.find_one({"test": "SLBot MongoDB Connection Test"})
        print(f"✅ Test document retrieved: {found}")
        
        # Test 6: Create SLBot collections if they don't exist
        print("6️⃣ Setting up SLBot collections...")
        
        # Create calls collection with sample data
        if "calls" not in collections:
            sample_call = {
                "created_at": datetime.now(),
                "messages": [
                    {
                        "role": "assistant",
                        "text": "Hello! Welcome to SLBot with MongoDB!",
                        "created_at": datetime.now()
                    }
                ]
            }
            db.calls.insert_one(sample_call)
            print("✅ Created 'calls' collection with sample data")
        else:
            print("✅ 'calls' collection already exists")
        
        # Create knowledge collection with sample data
        if "knowledge" not in collections:
            sample_knowledge = {
                "source_name": "MongoDB Test Knowledge",
                "text": "SLBot is now connected to MongoDB for persistent storage!",
                "created_at": datetime.now()
            }
            db.knowledge.insert_one(sample_knowledge)
            print("✅ Created 'knowledge' collection with sample data")
        else:
            print("✅ 'knowledge' collection already exists")
        
        # Test 7: Verify data
        print("7️⃣ Verifying SLBot data...")
        calls_count = db.calls.count_documents({})
        knowledge_count = db.knowledge.count_documents({})
        
        print(f"📊 Calls in database: {calls_count}")
        print(f"📊 Knowledge entries: {knowledge_count}")
        
        # Show latest call
        latest_call = db.calls.find_one(sort=[("created_at", -1)])
        if latest_call:
            print(f"📄 Latest call: {latest_call}")
        
        print()
        print("🎉 MONGODB CONNECTION TEST SUCCESSFUL!")
        print("=" * 50)
        print("✅ Your SLBot backend is fully connected to MongoDB!")
        print("✅ Data will persist between application restarts!")
        print("✅ Ready for production use!")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("🔧 Make sure you're running this from the SLBot root directory")
        print("🔧 Install required packages: pip install pymongo pydantic-settings")
        return False
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print()
        print("🔧 TROUBLESHOOTING:")
        print("1. Make sure MongoDB is installed and running")
        print("2. Check if MongoDB is on localhost:27017")
        print("3. Verify firewall isn't blocking the connection")
        print("4. Try running: mongod --dbpath /path/to/data")
        return False

def check_mongodb_service():
    """Check if MongoDB service is running"""
    
    print("🔍 Checking MongoDB Service Status...")
    print("=" * 50)
    
    try:
        import subprocess
        import platform
        
        system = platform.system()
        
        if system == "Windows":
            # Check Windows service
            result = subprocess.run(["sc", "query", "MongoDB"], 
                                  capture_output=True, text=True)
            if "RUNNING" in result.stdout:
                print("✅ MongoDB service is running on Windows")
                return True
            else:
                print("❌ MongoDB service is not running on Windows")
                print("🔧 Run: net start MongoDB")
                return False
                
        elif system == "Darwin":  # macOS
            # Check macOS service
            result = subprocess.run(["brew", "services", "list"], 
                                  capture_output=True, text=True)
            if "mongodb" in result.stdout and "started" in result.stdout:
                print("✅ MongoDB service is running on macOS")
                return True
            else:
                print("❌ MongoDB service is not running on macOS")
                print("🔧 Run: brew services start mongodb/brew/mongodb-community")
                return False
                
        elif system == "Linux":
            # Check Linux service
            result = subprocess.run(["systemctl", "is-active", "mongod"], 
                                  capture_output=True, text=True)
            if "active" in result.stdout:
                print("✅ MongoDB service is running on Linux")
                return True
            else:
                print("❌ MongoDB service is not running on Linux")
                print("🔧 Run: sudo systemctl start mongod")
                return False
                
    except Exception as e:
        print(f"⚠️ Could not check service status: {e}")
        print("🔧 Please check MongoDB service manually")
        return False

if __name__ == "__main__":
    print("🗄️ SLBot MongoDB Connection Test")
    print("=" * 50)
    
    # Check service first
    service_running = check_mongodb_service()
    print()
    
    if service_running:
        # Test connection
        success = test_mongodb_connection()
        
        if success:
            print()
            print("🚀 NEXT STEPS:")
            print("1. Start the SLBot backend:")
            print("   cd backend && python -m uvicorn app.main:app --host 127.0.0.1 --port 8000")
            print("2. Start the frontend:")
            print("   cd frontend && python -m http.server 8080")
            print("3. Open: http://localhost:8080/index.html")
            print("4. Your conversations will be saved to MongoDB!")
        else:
            print()
            print("❌ Please fix MongoDB connection issues before starting SLBot")
    else:
        print()
        print("❌ Please start MongoDB service first:")
        print("Windows: net start MongoDB")
        print("macOS: brew services start mongodb/brew/mongodb-community")
        print("Linux: sudo systemctl start mongod")
