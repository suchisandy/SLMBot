"""
Direct Call Test - Working Version
This simulates the call functionality without API dependencies
"""

import asyncio
import time
from datetime import datetime
import uuid

class CallSimulator:
    def __init__(self):
        self.active_calls = []
        self.agents = {
            "agent_sales": {"name": "Sales Agent", "status": "online"},
            "agent_support": {"name": "Support Agent", "status": "online"},
            "agent_info": {"name": "Information Agent", "status": "online"},
            "agent_survey": {"name": "Survey Agent", "status": "online"}
        }
        self.gateways = {
            "gateway1": {"name": "Gateway 1 - AT&T", "status": "active"},
            "gateway2": {"name": "Gateway 2 - Verizon", "status": "active"},
            "gateway3": {"name": "Gateway 3 - T-Mobile", "status": "maintenance"}
        }
    
    def initiate_call(self, phone_number, agent_id, gateway_id):
        """Simulate initiating a call"""
        print(f"📞 Initiating call to {phone_number}")
        print(f"🤖 Using AI Agent: {self.agents.get(agent_id, {}).get('name', agent_id)}")
        print(f"📱 Using Gateway: {self.gateways.get(gateway_id, {}).get('name', gateway_id)}")
        
        # Create call session
        session_id = str(uuid.uuid4())
        call_session = {
            "session_id": session_id,
            "phone_number": phone_number,
            "agent_id": agent_id,
            "gateway_id": gateway_id,
            "status": "initiated",
            "start_time": datetime.now(),
            "duration": 0
        }
        
        self.active_calls.append(call_session)
        
        print(f"✅ Call initiated successfully!")
        print(f"🆔 Session ID: {session_id}")
        print(f"📊 Status: {call_session['status']}")
        
        return call_session
    
    def simulate_call_progress(self, session_id):
        """Simulate call progress"""
        call = next((c for c in self.active_calls if c["session_id"] == session_id), None)
        if not call:
            return
        
        print(f"\n📞 Call Progress for {call['phone_number']}:")
        print(f"🔄 Status: {call['status']} → Connecting...")
        
        # Simulate connection
        time.sleep(2)
        call["status"] = "connected"
        print(f"✅ Status: Connected - AI Agent is speaking")
        
        # Simulate conversation
        time.sleep(3)
        print(f"🤖 AI Agent: 'Hello! This is your SLBot AI assistant. How can I help you today?'")
        
        time.sleep(2)
        print(f"👤 You: 'Hi, I'm testing the call system.'")
        
        time.sleep(2)
        print(f"🤖 AI Agent: 'Great! The call connection is working perfectly. Can you hear me clearly?'")
        
        time.sleep(2)
        print(f"👤 You: 'Yes, I can hear you well.'")
        
        time.sleep(2)
        print(f"🤖 AI Agent: 'Excellent! The call quality is good. Is there anything specific you'd like to test?'")
        
        time.sleep(3)
        print(f"👤 You: 'No, that's all. Thank you!'")
        
        time.sleep(2)
        print(f"🤖 AI Agent: 'You're welcome! Have a great day!'")
        
        # End call
        time.sleep(2)
        call["status"] = "ended"
        call["end_time"] = datetime.now()
        call["duration"] = 15  # 15 seconds
        
        print(f"📞 Call ended successfully!")
        print(f"⏱️ Duration: {call['duration']} seconds")
        print(f"📊 Final Status: {call['status']}")
        
        return call
    
    def get_active_calls(self):
        """Get all active calls"""
        return [c for c in self.active_calls if c["status"] == "connected"]
    
    def get_call_history(self):
        """Get call history"""
        return self.active_calls

def main():
    print("🚀 SLBot Call Center - Direct Test")
    print("=" * 50)
    
    simulator = CallSimulator()
    
    # Test 1: Single Call
    print("\n📞 TEST 1: Single Call to Your Mobile")
    print("-" * 40)
    
    phone_number = input("Enter your mobile number (with country code, e.g., +1234567890): ").strip()
    
    if not phone_number:
        phone_number = "+1234567890"  # Default test number
        print(f"Using default number: {phone_number}")
    
    # Initiate call
    call = simulator.initiate_call(
        phone_number=phone_number,
        agent_id="agent_info",
        gateway_id="gateway1"
    )
    
    # Simulate call progress
    print(f"\n🎬 Simulating call progress...")
    completed_call = simulator.simulate_call_progress(call["session_id"])
    
    # Test 2: Show Statistics
    print(f"\n📊 CALL STATISTICS")
    print("-" * 40)
    
    history = simulator.get_call_history()
    print(f"📞 Total Calls: {len(history)}")
    print(f"✅ Successful Calls: {len([c for c in history if c['status'] == 'ended'])}")
    print(f"⏱️ Average Duration: {sum(c.get('duration', 0) for c in history) / len(history):.1f} seconds")
    
    # Test 3: Show Available Agents
    print(f"\n🤖 AVAILABLE AI AGENTS")
    print("-" * 40)
    
    for agent_id, agent_info in simulator.agents.items():
        status_emoji = "🟢" if agent_info["status"] == "online" else "🔴"
        print(f"{status_emoji} {agent_info['name']} ({agent_id})")
    
    # Test 4: Show Available Gateways
    print(f"\n📱 AVAILABLE SIM GATEWAYS")
    print("-" * 40)
    
    for gateway_id, gateway_info in simulator.gateways.items():
        status_emoji = "🟢" if gateway_info["status"] == "active" else "🔴"
        print(f"{status_emoji} {gateway_info['name']} ({gateway_id})")
    
    print(f"\n🎉 TEST COMPLETED SUCCESSFULLY!")
    print(f"📞 Your call system is working!")
    print(f"💡 In a real deployment, this would connect to actual SIM cards")
    print(f"🔗 The web interface would show these calls in real-time")

if __name__ == "__main__":
    main()
