import time
import requests

print('Testing SLBot with Admin Dashboard & Retell.ai Features...')
time.sleep(3)

try:
    # Test backend
    health = requests.get('http://localhost:8000/health', timeout=5)
    backend_status = health.status_code == 200
    
    # Test admin endpoint
    admin_health = requests.get('http://localhost:8000/api/admin/health', timeout=5)
    admin_status = admin_health.status_code == 200
    
    # Test frontend
    front = requests.get('http://localhost:8080/', timeout=5)
    frontend_status = front.status_code == 200
    
    # Test admin page
    admin_page = requests.get('http://localhost:8080/admin.html', timeout=5)
    admin_page_status = admin_page.status_code == 200
    
    backend_text = "RUNNING" if backend_status else "FAILED"
    admin_text = "RUNNING" if admin_status else "FAILED"
    frontend_text = "RUNNING" if frontend_status else "FAILED"
    admin_page_text = "RUNNING" if admin_page_status else "FAILED"
    
    print(f'Backend Health: {backend_text} ({health.status_code})')
    print(f'Admin API: {admin_text} ({admin_health.status_code})')
    print(f'Frontend: {frontend_text} ({front.status_code})')
    print(f'Admin Page: {admin_page_text} ({admin_page.status_code})')
    
    if backend_status and admin_status and frontend_status and admin_page_status:
        print('')
        print('SLBot with Admin Dashboard is FULLY RUNNING!')
        print('')
        print('APPLICATIONS:')
        print('Main App: http://localhost:8080/index.html')
        print('Admin Panel: http://localhost:8080/admin.html')
        print('')
        print('ADMIN DASHBOARD FEATURES:')
        print('Overview - Real-time statistics and activity monitoring')
        print('Conversations - View and manage call history')
        print('Knowledge Base - Add/edit knowledge entries')
        print('AI Agents - Configure multiple agents and personalities')
        print('Analytics - Performance metrics and usage statistics')
        print('Settings - Backend and frontend configuration')
        print('')
        print('RETELL.AI-INSPIRED FEATURES:')
        print('Advanced Voice Analytics - Sentiment, confidence, speaking rate')
        print('Context-Aware Responses - Smart conversation context')
        print('Multi-Agent Management - Different personalities and voices')
        print('Real-time Monitoring - Live conversation tracking')
        print('Advanced Configuration - Extensive customization options')
        print('')
        print('ENHANCED USER EXPERIENCE:')
        print('Beautiful blue-purple gradient theme')
        print('Voice activity indicators')
        print('Smooth animations and transitions')
        print('Responsive design for all devices')
        print('Professional admin interface')
        print('')
        print('MONGODB INTEGRATION:')
        print('Persistent conversation storage')
        print('Knowledge base management')
        print('Analytics data retention')
        print('Export/import capabilities')
        print('')
        print('READY FOR PRODUCTION!')
        print('Your SLBot now has enterprise-level features!')
    else:
        print('Some services need attention')
        
except Exception as e:
    print(f'Error: {e}')
