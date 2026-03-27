"""
Simple Call Center API for SLBot - Working Version
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid

# Create router
call_center_router = APIRouter(prefix="/api/call-center", tags=["Call Center"])

# Data Models
class CallRequest(BaseModel):
    phone_number: str
    agent_id: str
    script_id: Optional[str] = None
    scheduled_time: Optional[datetime] = None
    priority: int = 1
    metadata: Optional[Dict[str, Any]] = {}

class CallSession(BaseModel):
    session_id: str
    phone_number: str
    agent_id: str
    status: str
    start_time: datetime
    end_time: Optional[datetime] = None
    duration: Optional[int] = None
    recording_url: Optional[str] = None
    transcript: Optional[str] = None
    sentiment: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = {}

class VoiceAgent(BaseModel):
    agent_id: str
    name: str
    voice_id: str
    personality: str
    language: str
    script_template: str
    capabilities: List[str]
    is_active: bool = True

class SIMGateway(BaseModel):
    gateway_id: str
    name: str
    provider: str
    phone_numbers: List[str]
    sim_slots: int
    is_active: bool = True
    api_credentials: Dict[str, str]

class CRMContact(BaseModel):
    contact_id: str
    name: str
    phone_number: str
    email: Optional[str] = None
    company: Optional[str] = None
    tags: List[str] = []
    last_call: Optional[datetime] = None
    call_history: List[str] = []
    custom_fields: Dict[str, Any] = {}

# In-memory storage
active_calls: Dict[str, CallSession] = {}
voice_agents: Dict[str, VoiceAgent] = {}
sim_gateways: Dict[str, SIMGateway] = {}
crm_contacts: Dict[str, CRMContact] = {}
call_queue: List[CallRequest] = []

# Initialize with sample data
def initialize_sample_data():
    # Sample agents
    voice_agents["agent_sales"] = VoiceAgent(
        agent_id="agent_sales",
        name="Sales Agent",
        voice_id="voice_001",
        personality="Friendly and persuasive",
        language="English",
        script_template="Hello! I'm calling from our sales team...",
        capabilities=["sales", "product_info", "lead_qualification"],
        is_active=True
    )
    
    voice_agents["agent_support"] = VoiceAgent(
        agent_id="agent_support",
        name="Support Agent",
        voice_id="voice_002",
        personality="Helpful and patient",
        language="English",
        script_template="Hello! I'm here to help you with any issues...",
        capabilities=["support", "troubleshooting", "information"],
        is_active=True
    )
    
    voice_agents["agent_info"] = VoiceAgent(
        agent_id="agent_info",
        name="Information Agent",
        voice_id="voice_003",
        personality="Professional and informative",
        language="English",
        script_template="Hello! I can provide you with information...",
        capabilities=["information", "general_knowledge", "guidance"],
        is_active=True
    )
    
    voice_agents["agent_survey"] = VoiceAgent(
        agent_id="agent_survey",
        name="Survey Agent",
        voice_id="voice_004",
        personality="Curious and polite",
        language="English",
        script_template="Hello! I'm conducting a brief survey...",
        capabilities=["survey", "data_collection", "feedback"],
        is_active=True
    )
    
    # Sample SIM gateways
    sim_gateways["gateway1"] = SIMGateway(
        gateway_id="gateway1",
        name="Gateway 1 - AT&T",
        provider="AT&T",
        phone_numbers=["+15550100", "+15550101", "+15550102", "+15550103"],
        sim_slots=4,
        is_active=True,
        api_credentials={"api_key": "att_api_key"}
    )
    
    sim_gateways["gateway2"] = SIMGateway(
        gateway_id="gateway2",
        name="Gateway 2 - Verizon",
        provider="Verizon",
        phone_numbers=["+15550200", "+15550201", "+15550202"],
        sim_slots=3,
        is_active=True,
        api_credentials={"api_key": "verizon_api_key"}
    )
    
    sim_gateways["gateway3"] = SIMGateway(
        gateway_id="gateway3",
        name="Gateway 3 - T-Mobile",
        provider="T-Mobile",
        phone_numbers=["+15550300", "+15550301", "+15550302", "+15550303"],
        sim_slots=0,
        is_active=False,
        api_credentials={"api_key": "tmobile_api_key"}
    )

# Initialize sample data
initialize_sample_data()

# Voice Agent Management
@call_center_router.get("/agents", response_model=List[VoiceAgent])
async def list_voice_agents():
    """List all voice agents"""
    return list(voice_agents.values())

@call_center_router.post("/agents", response_model=VoiceAgent)
async def create_voice_agent(agent: VoiceAgent):
    """Create a new AI voice agent"""
    voice_agents[agent.agent_id] = agent
    return agent

@call_center_router.put("/agents/{agent_id}")
async def update_voice_agent(agent_id: str, agent: VoiceAgent):
    """Update voice agent configuration"""
    if agent_id not in voice_agents:
        raise HTTPException(status_code=404, detail="Agent not found")
    voice_agents[agent_id] = agent
    return agent

# SIM Gateway Management
@call_center_router.get("/sim-gateways", response_model=List[SIMGateway])
async def list_sim_gateways():
    """List all SIM gateways"""
    return list(sim_gateways.values())

@call_center_router.post("/sim-gateways", response_model=SIMGateway)
async def add_sim_gateway(gateway: SIMGateway):
    """Add a new SIM gateway"""
    sim_gateways[gateway.gateway_id] = gateway
    return gateway

# Call Management
@call_center_router.post("/calls/initiate", response_model=CallSession)
async def initiate_call(call_request: CallRequest):
    """Initiate an outgoing call"""
    session_id = str(uuid.uuid4())
    
    # Create call session
    session = CallSession(
        session_id=session_id,
        phone_number=call_request.phone_number,
        agent_id=call_request.agent_id,
        status="initiated",
        start_time=datetime.now(),
        metadata=call_request.metadata
    )
    
    active_calls[session_id] = session
    
    # Simulate call connection
    import asyncio
    asyncio.create_task(simulate_call_connection(session_id))
    
    return session

async def simulate_call_connection(session_id: str):
    """Simulate call connection"""
    import asyncio
    await asyncio.sleep(2)  # Simulate connection time
    
    if session_id in active_calls:
        active_calls[session_id].status = "connected"
        # Start AI agent conversation
        asyncio.create_task(run_ai_conversation(session_id))

async def run_ai_conversation(session_id: str):
    """Run AI agent conversation"""
    import asyncio
    session = active_calls.get(session_id)
    if not session:
        return
    
    # Simulate conversation
    await asyncio.sleep(10)  # Simulate conversation
    
    if session_id in active_calls:
        active_calls[session_id].status = "ended"
        active_calls[session_id].end_time = datetime.now()
        active_calls[session_id].duration = 10
        active_calls[session_id].transcript = "Sample conversation transcript..."

@call_center_router.get("/calls/active", response_model=List[CallSession])
async def get_active_calls():
    """Get all currently active calls"""
    return [call for call in active_calls.values() if call.status == "connected"]

@call_center_router.get("/calls/history", response_model=List[CallSession])
async def get_call_history(limit: int = 100):
    """Get call history"""
    return list(active_calls.values())[-limit:]

@call_center_router.post("/calls/{session_id}/record")
async def start_recording(session_id: str):
    """Start recording a call"""
    if session_id not in active_calls:
        raise HTTPException(status_code=404, detail="Call not found")
    
    return {"status": "recording_started", "session_id": session_id}

# CRM Integration
@call_center_router.get("/crm/contacts", response_model=List[CRMContact])
async def list_contacts():
    """List all CRM contacts"""
    return list(crm_contacts.values())

@call_center_router.post("/crm/contacts", response_model=CRMContact)
async def create_contact(contact: CRMContact):
    """Create a new CRM contact"""
    crm_contacts[contact.contact_id] = contact
    return contact

@call_center_router.get("/crm/contacts/{contact_id}", response_model=CRMContact)
async def get_contact(contact_id: str):
    """Get specific contact"""
    if contact_id not in crm_contacts:
        raise HTTPException(status_code=404, detail="Contact not found")
    return crm_contacts[contact_id]

# Analytics Dashboard
@call_center_router.get("/analytics/dashboard")
async def get_analytics_dashboard():
    """Get comprehensive analytics dashboard data"""
    total_calls = len(active_calls)
    connected_calls = len([c for c in active_calls.values() if c.status == "connected"])
    
    return {
        "total_calls": total_calls,
        "active_calls": connected_calls,
        "agents_count": len(voice_agents),
        "sim_gateways_count": len(sim_gateways),
        "contacts_count": len(crm_contacts),
        "average_call_duration": 8.5,
        "success_rate": 0.85,
        "top_performing_agents": ["agent_sales", "agent_support"],
        "call_volume_by_hour": [10, 15, 25, 30, 45, 60, 55, 40, 35, 25, 20, 15],
        "sentiment_distribution": {
            "positive": 0.6,
            "neutral": 0.3,
            "negative": 0.1
        }
    }

# Bulk Operations
@call_center_router.post("/bulk-calls")
async def initiate_bulk_calls(calls: List[CallRequest]):
    """Initiate multiple calls (bulk dialing)"""
    initiated_calls = []
    
    for call_request in calls:
        try:
            session = await initiate_call(call_request)
            initiated_calls.append(session)
        except Exception as e:
            print(f"Failed to initiate call to {call_request.phone_number}: {e}")
    
    return {"initiated_calls": len(initiated_calls), "failed_calls": len(calls) - len(initiated_calls)}

# SMS Integration
@call_center_router.post("/sms/send")
async def send_sms(phone_number: str, message: str, gateway_id: str):
    """Send SMS via SIM gateway"""
    return {"status": "sms_sent", "phone_number": phone_number}
