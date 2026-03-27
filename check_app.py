import time
import requests

print('🚀 Starting SLBot Application...')
time.sleep(3)

# Test backend
try:
    health = requests.get('http://localhost:8000/health', timeout=5)
    backend_status = health.status_code == 200
    print(f'Backend: {"RUNNING" if backend_status else "FAILED"} ({health.status_code})')
except:
    backend_status = False
    print('Backend: FAILED (connection error)')

# Test frontend
try:
    front = requests.get('http://localhost:8080/', timeout=5)
    frontend_status = front.status_code == 200
    print(f'Frontend: {"RUNNING" if frontend_status else "FAILED"} ({front.status_code})')
except:
    frontend_status = False
    print('Frontend: FAILED (connection error)')

print('')
print('=== APPLICATION STATUS ===')
if backend_status and frontend_status:
    print('SLBot is FULLY RUNNING!')
    print('')
    print('MAIN APPLICATION:')
    print('http://localhost:8080/index.html')
    print('')
    print('POWERED BY:')
    print('Microsoft Phi-3 Mini (3.8B parameters)')
    print('')
    print('FEATURES:')
    print('- Voice Recognition')
    print('- Text-to-Speech')
    print('- Phi-3 Enhanced Responses')
    print('- Real-time Conversation')
    print('- Call Management')
    print('- Clean Codebase (60+ files removed)')
    print('')
    print('READY TO USE!')
else:
    print('Some services need attention')
    if not backend_status:
        print('- Backend: Check port 8000')
    if not frontend_status:
        print('- Frontend: Check port 8080')
