# 📋 SLMBot Master Standard Operating Procedure (SOP)

## 🎯 PURPOSE
This document provides a complete, step-by-step guide for setting up, running, and maintaining the SLMBot AI Voice Assistant system.

---

## 🚀 SECTION 1: INITIAL SETUP

### 1.1 System Requirements
- **Operating System**: Windows 10/11, macOS, or Linux
- **Python**: 3.8+ (recommended 3.13)
- **RAM**: 8GB+ minimum
- **Storage**: 5GB+ free space
- **MongoDB**: Community Server
- **Browser**: Modern browser with Web Speech API support

### 1.2 Installation Steps

#### Step 1: Clone/Access Repository
```bash
# Navigate to project directory
cd SLMBot
```

#### Step 2: Install MongoDB
**Windows:**
```bash
# Option 1: Download installer
# Visit: https://www.mongodb.com/try/download/community

# Option 2: Use Chocolatey
choco install mongodb-community

# Start MongoDB service
net start MongoDB
```

**macOS:**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb/brew/mongodb-community
```

**Linux:**
```bash
sudo apt-get update
sudo apt-get install -y mongodb-org
sudo systemctl start mongod
sudo systemctl enable mongod
```

#### Step 3: Setup Python Environment
```bash
# Navigate to backend directory
cd backend

# Install requirements
pip install -r requirements.txt
pip install -r requirements_phi3.txt

# Navigate back to root
cd ..
```

---

## 🗄️ SECTION 2: DATABASE CONFIGURATION

### 2.1 Create Database and Collections
```bash
# Open MongoDB Shell
mongo  # Windows
mongosh  # macOS/Linux

# Create SLBot database
use slmbot

# Create initial collections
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

db.knowledge.insertOne({
    "source_name": "Test Knowledge",
    "text": "This is a test knowledge entry for SLBot.",
    "created_at": new Date()
})

# Verify setup
show collections
db.calls.find().pretty()
db.knowledge.find().pretty()
```

### 2.2 Test Database Connection
```bash
# Run test script
python test_mongodb_connection.py

# Expected output:
# ✅ MongoDB connection successful!
# ✅ Connected to database: slmbot
# 📁 Collections: ['calls', 'knowledge']
```

---

## 🖥️ SECTION 3: APPLICATION STARTUP

### 3.1 Start Backend Server
```bash
# Navigate to backend directory
cd backend

# Start FastAPI server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8080

# Expected output:
# INFO:     Will watch for changes in these directories
# INFO:     Uvicorn running on http://0.0.0.0:8080
# INFO:     Started reloader process
```

### 3.2 Verify Backend Health
```bash
# Test health endpoint
curl http://localhost:8080/health

# Expected response: {"status":"ok"}
```

### 3.3 Access Applications
Open your browser and navigate to:

- **Main Application**: http://localhost:8080
- **Admin Dashboard**: http://localhost:8080/admin.html
- **API Documentation**: http://localhost:8080/docs

---

## 🎤 SECTION 4: APPLICATION USAGE

### 4.1 Main Application Usage
1. **Open**: http://localhost:8080
2. **Enter Phone Number**: Any valid phone number format
3. **Click "Dial & Start Call"**: Initiates conversation
4. **Allow Microphone**: Grant browser microphone permissions
5. **Interact**: 
   - Click "Start Mic" for voice input
   - Type questions in text field
   - Use "End Call" when finished

### 4.2 Admin Dashboard Usage
1. **Open**: http://localhost:8080/admin.html
2. **Monitor**: Real-time conversation updates every 10 seconds
3. **Navigate**: Use tabs for different sections:
   - Overview: System statistics
   - Conversations: Live conversation data
   - Knowledge Base: Knowledge management
   - AI Agents: Agent configuration
   - Analytics: System analytics
   - Settings: System settings

---

## 🔧 SECTION 5: MAINTENANCE PROCEDURES

### 5.1 Daily Checks
- [ ] Verify MongoDB service is running
- [ ] Check backend server health
- [ ] Monitor application functionality
- [ ] Review error logs

### 5.2 Weekly Maintenance
- [ ] Backup MongoDB database
- [ ] Update dependencies if needed
- [ ] Review system performance
- [ ] Clean up old conversation logs

### 5.3 Monthly Tasks
- [ ] Full system backup
- [ ] Security updates
- [ ] Performance optimization review
- [ ] Knowledge base updates

---

## 🚨 SECTION 6: TROUBLESHOOTING

### 6.1 Common Issues & Solutions

#### Issue: "Connection refused" on MongoDB
**Symptoms**: Backend fails to start with database connection errors
**Solution**:
```bash
# Start MongoDB service
net start MongoDB  # Windows
brew services start mongodb/brew/mongodb-community  # macOS
sudo systemctl start mongod  # Linux
```

#### Issue: Port 8080 already in use
**Symptoms**: Server fails to start with port conflict
**Solution**:
```bash
# Find process using port 8080
netstat -ano | findstr :8080  # Windows
lsof -i :8080  # macOS/Linux

# Kill process or use different port
python -m uvicorn app.main:app --port 8081
```

#### Issue: Microphone not working
**Symptoms**: Voice input not responding
**Solution**:
1. Check browser microphone permissions
2. Ensure HTTPS is used (required for microphone)
3. Test with different browser
4. Check system microphone settings

#### Issue: Phi-3 model not responding
**Symptoms**: AI responses are generic or error messages
**Solution**:
1. Check backend logs for model loading errors
2. Verify requirements_phi3.txt dependencies
3. Restart backend server
4. Check system resources (RAM/CPU)

### 6.2 Error Log Locations
- **Backend Logs**: Terminal output from uvicorn server
- **Frontend Logs**: Browser developer console (F12)
- **MongoDB Logs**: MongoDB log files in installation directory

---

## 📊 SECTION 7: MONITORING

### 7.1 Health Check Endpoints
- **Backend Health**: `GET /health`
- **API Status**: `GET /docs`
- **Database Test**: Run `test_mongodb_connection.py`

### 7.2 Performance Monitoring
- **Response Times**: Monitor API response speeds
- **Database Performance**: Check MongoDB query times
- **Resource Usage**: Monitor CPU, RAM, and disk usage
- **Error Rates**: Track application error frequency

### 7.3 Dashboard Monitoring
- **Real-time Updates**: Admin dashboard shows live data
- **Conversation Metrics**: Track active conversations
- **System Status**: Overall system health indicators

---

## 🔄 SECTION 8: BACKUP & RECOVERY

### 8.1 Database Backup
```bash
# Create backup
mongodump --db slmbot --out /path/to/backup/

# Restore backup
mongorestore --db slmbot /path/to/backup/slmbot/
```

### 8.2 Application Backup
```bash
# Backup entire application
tar -czf SLMBot_backup_$(date +%Y%m%d).tar.gz SLMBot/

# Include configuration files
cp .env .env.backup
cp backend/app/config.py backend/app/config.py.backup
```

### 8.3 Recovery Procedures
1. **Stop Application**: Stop backend server
2. **Restore Database**: Use mongorestore if needed
3. **Restart Services**: Start MongoDB and backend
4. **Verify Functionality**: Test all features
5. **Check Data**: Verify conversation history and knowledge base

---

## 🎯 SECTION 9: SECURITY

### 9.1 Security Best Practices
- **Environment Variables**: Use `.env` files for sensitive data
- **Database Security**: Enable MongoDB authentication
- **API Security**: Implement rate limiting and authentication
- **Regular Updates**: Keep dependencies updated

### 9.2 Access Control
- **Admin Dashboard**: Implement user authentication
- **API Endpoints**: Secure sensitive endpoints
- **Database Access**: Restrict database user permissions
- **Network Security**: Use HTTPS in production

---

## 📋 SECTION 10: CHECKLISTS

### 10.1 Pre-Startup Checklist
- [ ] MongoDB installed and running
- [ ] Python dependencies installed
- [ ] Database created and configured
- [ ] Configuration files set up
- [ ] Ports 8080 and 27017 available
- [ ] Browser microphone permissions ready

### 10.2 Post-Startup Verification
- [ ] Backend server responding on port 8080
- [ ] Health endpoint returning 200 OK
- [ ] Main application loading correctly
- [ ] Admin dashboard accessible
- [ ] Voice functionality working
- [ ] Database connections active
- [ ] Real-time updates functioning

### 10.3 Shutdown Checklist
- [ ] Save any active work
- [ ] Stop backend server (Ctrl+C)
- [ ] Optionally stop MongoDB service
- [ ] Backup important data if needed
- [ ] Document any issues encountered

---

## 📞 SECTION 11: SUPPORT

### 11.1 Documentation References
- **API Documentation**: http://localhost:8080/docs
- **System Status**: SYSTEM_STATUS_REPORT.md
- **MongoDB Guide**: MONGODB_CONNECTION_GUIDE.md
- **Voice Features**: VOICE_ASSISTANT_README.md

### 11.2 Contact Information
- **Technical Support**: Refer to project documentation
- **Bug Reports**: Use project issue tracking
- **Feature Requests**: Submit through project channels

---

## 📝 SECTION 12: CHANGE LOG

### Version History
- **v1.0**: Initial SOP creation
- **v1.1**: Added troubleshooting section
- **v1.2**: Updated security procedures
- **v1.3**: Added backup and recovery procedures

### Last Updated
- **Date**: 2026-03-24
- **Updated By**: System Administrator
- **Changes**: Consolidated all SOPs into master document

---

## 🎉 CONCLUSION

This Master SOP provides comprehensive procedures for the complete SLMBot system lifecycle. Follow these procedures to ensure reliable operation, proper maintenance, and quick resolution of issues.

**For immediate assistance, refer to the troubleshooting section or check the system status documentation.**

---

*This SOP should be reviewed and updated regularly to reflect system changes and improvements.*
