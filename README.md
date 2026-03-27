<<<<<<< HEAD
# SLMBot - AI Voice Assistant

An intelligent voice-powered assistant using Microsoft Phi-3 Mini for enhanced conversation capabilities.

## Features

- 🎤 **Voice Recognition** - Web Speech API for hands-free interaction
- 🔊 **Text-to-Speech** - Natural voice responses
- 🤖 **Phi-3 Mini** - Enhanced AI responses with 3.8B parameter model
- 💬 **Real-time Conversation** - Natural dialogue flow
- 📞 **Call Management** - Simulated phone call interface
- 🧠 **Knowledge Base** - RAG-powered information retrieval

## Quick Start

1. **Backend Setup**
   ```bash
   cd backend
   pip install -r requirements.txt
   pip install -r requirements_phi3.txt
   python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
   ```

2. **Frontend Setup**
   ```bash
   cd frontend
   python -m http.server 8080
   ```

3. **Open Application**
   ```
   http://localhost:8080/index.html
   ```

## Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Phi-3 Mini** - Microsoft's 3.8B parameter language model
- **MongoDB** - Document database for conversation storage
- **Custom Embeddings** - SimHash-style semantic search
- **RAG System** - Retrieval Augmented Generation

### Frontend
- **HTML5/CSS3** - Modern responsive design
- **JavaScript** - Web Speech API integration
- **Speech Recognition** - Voice input processing
- **Speech Synthesis** - Text-to-speech output

## API Endpoints

- `GET /health` - Health check
- `POST /api/calls/start` - Start new call session
- `POST /api/calls/{call_id}/message` - Send message with Phi-3 processing
- `GET /api/calls/{call_id}` - Get call details

## Model Information

**Phi-3 Mini Specifications:**
- Parameters: 3.8 billion
- Context Length: 4K tokens
- Architecture: Transformer
- License: MIT (Commercial use allowed)

## Usage

1. Enter any phone number
2. Click "Dial & Start Call"
3. Allow microphone permissions
4. Click "Start Mic" or type questions
5. Enjoy AI-powered conversation!

## Requirements

- Python 3.8+
- MongoDB running on localhost:27017
- Modern web browser with Web Speech API support
- 8GB+ RAM recommended for Phi-3 Mini
=======
# SLMBot
>>>>>>> 673907cef555036d6e48ea81af65e27ce7068ad4
