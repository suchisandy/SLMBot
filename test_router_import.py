# Test call center router import
import sys
import os

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from app.api.call_center_simple import call_center_router
    print("✅ Successfully imported call_center_router")
    print(f"📋 Router prefix: {call_center_router.prefix}")
    print(f"🏷️ Router tags: {call_center_router.tags}")
    print(f"📊 Number of routes: {len(call_center_router.routes)}")
    
    # List all routes
    for route in call_center_router.routes:
        print(f"   📍 {route.methods} {route.path}")
        
except Exception as e:
    print(f"❌ Failed to import call_center_router: {e}")
    import traceback
    traceback.print_exc()

try:
    from app.main import create_app
    app = create_app()
    print("✅ Successfully created FastAPI app")
    
    # Check all routes in the app
    print(f"📊 Total routes in app: {len(app.routes)}")
    
    for route in app.routes:
        if hasattr(route, 'prefix'):
            print(f"   � {route.methods} {route.prefix}{route.path}")
        else:
            print(f"   📍 {route.methods} {route.path}")
        
except Exception as e:
    print(f"❌ Failed to create app: {e}")
    import traceback
    traceback.print_exc()
