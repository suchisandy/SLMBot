import requests

try:
    response = requests.get('http://localhost:8000/api/admin/stats', timeout=5)
    print(f'Status: {response.status_code}')
    if response.status_code == 200:
        print('Response:', response.json())
    else:
        print('Error:', response.text)
except Exception as e:
    print(f'Error: {e}')
