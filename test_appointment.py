import time
import requests

print('Testing appointment booking...')
time.sleep(3)

try:
    start = requests.post('http://localhost:8000/api/calls/start', 
                         headers={'Content-Type': 'application/json'}, 
                         data='{}', timeout=5)
    
    if start.status_code == 200:
        call_id = start.json()['call_id']
        print(f'Call: {call_id}')
        
        # Test appointment booking
        msg = requests.post(f'http://localhost:8000/api/calls/{call_id}/message',
                           headers={'Content-Type': 'application/json'},
                           json={'text': 'I want to book an appointment'}, timeout=10)
        
        print(f'Status: {msg.status_code}')
        if msg.status_code == 200:
            data = msg.json()
            answer = data.get("answer", "No answer")
            print(f'Answer: {answer[:80]}...')
            print(f'Intent: {data.get("intent", "unknown")}')
            
            if 'appointment' in answer.lower():
                print('Appointment Booking: WORKING!')
            else:
                print('Appointment Booking: NOT WORKING')
        else:
            print(f'Error: {msg.text}')
    else:
        print(f'Start failed: {start.status_code}')
        
except Exception as e:
    print(f'Error: {e}')
