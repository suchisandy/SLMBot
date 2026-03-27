import time
import requests

print('Waiting for backend to start...')
time.sleep(3)

# Test appointment booking
try:
    start = requests.post('http://localhost:8000/api/calls/start', 
                         headers={'Content-Type': 'application/json'}, 
                         data='{}', timeout=5)
    
    if start.status_code == 200:
        call_id = start.json()['call_id']
        print(f'Call started: {call_id}')
        
        # Test appointment booking
        booking_msg = requests.post(f'http://localhost:8000/api/calls/{call_id}/message',
                                   headers={'Content-Type': 'application/json'},
                                   json={'text': 'I want to book an appointment'}, timeout=10)
        
        print(f'Booking Status: {booking_msg.status_code}')
        
        if booking_msg.status_code == 200:
            data = booking_msg.json()
            print(f'Booking Response: {data.get("answer", "No answer")[:100]}...')
            print('Appointment Booking: WORKING')
        else:
            print(f'Booking Error: {booking_msg.text}')
    else:
        print(f'Start Error: {start.status_code}')
        
except Exception as e:
    print(f'Error: {e}')
