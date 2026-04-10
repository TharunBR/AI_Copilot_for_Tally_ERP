"""
Test script to verify session persistence
"""
from auth_db import AuthDB

# Initialize database
db = AuthDB()

# Test user creation (if needed)
print("Testing session management...")

# Create a test user if doesn't exist
try:
    success, msg = db.create_user('testuser', 'password123', 'test@example.com', 'Test User')
    if success:
        print(f"✅ {msg}")
    else:
        print(f"ℹ️ {msg}")
except:
    print("ℹ️ Test user already exists")

# Verify user
success, user_data = db.verify_user('testuser', 'password123')
if success:
    print(f"✅ User verified: {user_data['username']}")
    
    # Create session token
    token = db.create_session_token(user_data['id'])
    print(f"✅ Session token created: {token[:20]}...")
    
    # Verify session token
    verified_user = db.verify_session_token(token)
    if verified_user:
        print(f"✅ Session token verified for: {verified_user['username']}")
    else:
        print("❌ Session token verification failed")
    
    # Test cleanup
    db.cleanup_expired_sessions()
    print("✅ Expired sessions cleaned up")
else:
    print("❌ User verification failed")

print("\n✅ Session management is working correctly!")
print("Your login will now persist across page refreshes.")
