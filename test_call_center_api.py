# Test call center API endpoints
import requests
import json

def test_call_center_api():
    base_url = "http://localhost:8000"
    
    print("🧪 Testing Call Center API Endpoints...")
    print("=" * 50)
    
    # Test 1: Check if call center routes are loaded
    try:
        response = requests.get(f"{base_url}/api/call-center/agents")
        print(f"✅ GET /api/call-center/agents: {response.status_code}")
        if response.status_code == 200:
            print(f"   Response: {response.json()}")
        else:
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"❌ GET /api/call-center/agents: {e}")
    
    # Test 2: Check available routes
    try:
        response = requests.get(f"{base_url}/api/call-center/analytics/dashboard")
        print(f"✅ GET /api/call-center/analytics/dashboard: {response.status_code}")
        if response.status_code == 200:
            print(f"   Response: {response.json()}")
        else:
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"❌ GET /api/call-center/analytics/dashboard: {e}")
    
    # Test 3: Test call initiation
    try:
        call_data = {
            "phone_number": "+1234567890",
            "agent_id": "agent_sales",
            "metadata": {"test": True}
        }
        response = requests.post(f"{base_url}/api/call-center/calls/initiate", 
                               json=call_data)
        print(f"✅ POST /api/call-center/calls/initiate: {response.status_code}")
        if response.status_code == 200:
            print(f"   Response: {response.json()}")
        else:
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"❌ POST /api/call-center/calls/initiate: {e}")
    
    # Test 4: Check all available routes
    try:
        response = requests.get(f"{base_url}/api/call-center/sim-gateways")
        print(f"✅ GET /api/call-center/sim-gateways: {response.status_code}")
        if response.status_code == 200:
            print(f"   Response: {response.json()}")
        else:
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"❌ GET /api/call-center/sim-gateways: {e}")
    
    print("=" * 50)
    print("🔍 If all tests show 404, the call center routes are not loaded")
    print("🔧 Check the backend console for import errors")

if __name__ == "__main__":
    test_call_center_api()
