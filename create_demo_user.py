"""
Demo User Creation Script
Creates a demo user account for testing the premium app
"""

from auth_db import AuthDB

def create_demo_user():
    db = AuthDB()
    
    # Demo user credentials
    username = "demo"
    password = "demo123"
    email = "demo@tallyai.com"
    full_name = "Demo User"
    
    print("🚀 Creating demo user account...")
    print(f"Username: {username}")
    print(f"Password: {password}")
    print(f"Email: {email}")
    print()
    
    success, message = db.create_user(username, password, email, full_name)
    
    if success:
        print("✅ Demo user created successfully!")
        print()
        print("You can now login with:")
        print(f"  Username: {username}")
        print(f"  Password: {password}")
        print()
        print("Run: streamlit run app_premium.py")
    else:
        print(f"❌ {message}")
        if "already exists" in message:
            print()
            print("Demo user already exists. Use these credentials:")
            print(f"  Username: {username}")
            print(f"  Password: {password}")

if __name__ == "__main__":
    create_demo_user()
