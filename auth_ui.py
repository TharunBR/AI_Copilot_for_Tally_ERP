import streamlit as st
from auth_db import AuthDB
import json
import hashlib
import time

def get_session_id():
    """Generate a unique session ID based on browser session"""
    # Use Streamlit's session ID if available
    if hasattr(st, 'session_state') and hasattr(st.session_state, '_session_id'):
        return st.session_state._session_id
    # Fallback to a generated ID stored in session state
    if 'session_id' not in st.session_state:
        st.session_state.session_id = hashlib.md5(str(time.time()).encode()).hexdigest()
    return st.session_state.session_id

def init_session_state():
    """Initialize session state variables with persistence"""
    # Initialize basic session state
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user' not in st.session_state:
        st.session_state.user = None
    if 'show_signup' not in st.session_state:
        st.session_state.show_signup = False
    if 'session_initialized' not in st.session_state:
        st.session_state.session_initialized = True
        # Try to restore from query params on first load
        restore_from_query_params()

def restore_from_query_params():
    """Restore session from URL query parameters"""
    try:
        # Check if we have auth token in query params
        if 'auth_token' in st.query_params:
            token = st.query_params['auth_token']
            # Verify token with database
            db = AuthDB()
            user_data = db.verify_session_token(token)
            if user_data:
                st.session_state.authenticated = True
                st.session_state.user = user_data
                st.session_state.auth_token = token
    except Exception as e:
        pass

def save_session():
    """Save session by adding auth token to URL"""
    if st.session_state.authenticated and st.session_state.user:
        # Generate session token
        db = AuthDB()
        token = db.create_session_token(st.session_state.user['id'])
        st.session_state.auth_token = token
        
        # Add token to query params
        st.query_params['auth_token'] = token

def clear_session():
    """Clear session"""
    if 'auth_token' in st.session_state:
        db = AuthDB()
        db.delete_session_token(st.session_state.auth_token)
    
    # Clear query params
    if 'auth_token' in st.query_params:
        del st.query_params['auth_token']

def apply_premium_styles():
    """Apply premium minimalistic CSS styling with glassmorphism"""
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
        
        /* Premium color scheme */
        :root {
            --primary: #6366f1;
            --primary-dark: #4f46e5;
            --secondary: #8b5cf6;
            --accent: #06b6d4;
            --success: #10b981;
            --warning: #f59e0b;
            --error: #ef4444;
            --bg-gradient-start: #667eea;
            --bg-gradient-end: #764ba2;
            --glass-bg: rgba(255, 255, 255, 0.1);
            --glass-border: rgba(255, 255, 255, 0.2);
        }
        
        /* Main container with animated gradient */
        .stApp {
            background: linear-gradient(-45deg, #667eea, #764ba2, #f093fb, #4facfe);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        /* Floating particles effect */
        .stApp::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: 
                radial-gradient(circle at 20% 30%, rgba(255, 255, 255, 0.1) 0%, transparent 50%),
                radial-gradient(circle at 80% 70%, rgba(255, 255, 255, 0.08) 0%, transparent 50%),
                radial-gradient(circle at 40% 80%, rgba(255, 255, 255, 0.06) 0%, transparent 50%);
            pointer-events: none;
            z-index: 0;
        }
        
        /* Remove default Streamlit padding/margins */
        .block-container {
            padding-top: 2rem !important;
            padding-bottom: 1rem !important;
            max-width: 1400px !important;
        }
        
        /* Glassmorphic tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 12px;
            background: transparent;
            border-bottom: none;
        }
        
        .stTabs [data-baseweb="tab"] {
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 12px 12px 0 0;
            color: white;
            font-weight: 600;
            padding: 14px 28px;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }
        
        .stTabs [data-baseweb="tab"]:hover {
            background: rgba(255, 255, 255, 0.25);
            transform: translateY(-2px);
        }
        
        .stTabs [aria-selected="true"] {
            background: rgba(255, 255, 255, 0.98);
            color: #667eea;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }
        
        .stTabs [data-baseweb="tab-panel"] {
            background: rgba(255, 255, 255, 0.25);
            backdrop-filter: blur(20px);
            border-radius: 0 16px 16px 16px;
            padding: 2.5rem;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.3);
        }
        
        /* Animated logo header */
        .login-header {
            text-align: center;
            color: #FFFFFF;
            font-size: 3.5rem;
            font-weight: 800;
            margin-bottom: 0.5rem;
            text-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
            letter-spacing: -1px;
            animation: fadeInDown 0.8s ease-out;
        }
        
        @keyframes fadeInDown {
            from {
                opacity: 0;
                transform: translateY(-30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .login-subtitle {
            text-align: center;
            color: rgba(255, 255, 255, 0.95);
            font-size: 1.15rem;
            margin-bottom: 3rem;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
            font-weight: 400;
            animation: fadeInUp 0.8s ease-out 0.2s both;
        }
        
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        /* Modern input fields with glassmorphic background */
        .stTextInput > div > div > input,
        .stTextInput > div > div > input[type="password"] {
            border-radius: 12px;
            border: 2px solid rgba(255, 255, 255, 0.3);
            padding: 14px 18px;
            font-size: 1rem;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(10px);
            color: #1e293b;
            font-family: 'Inter', sans-serif;
            font-weight: 500;
        }
        
        .stTextInput > div > div > input::placeholder {
            color: rgba(30, 41, 59, 0.6);
            font-weight: 400;
        }
        
        .stTextInput > div > div > input:focus,
        .stTextInput > div > div > input[type="password"]:focus {
            border-color: rgba(255, 255, 255, 0.6);
            box-shadow: 0 0 0 4px rgba(255, 255, 255, 0.2);
            background: rgba(255, 255, 255, 0.25);
            backdrop-filter: blur(15px);
            transform: translateY(-1px);
        }
        
        .stTextInput > label {
            font-weight: 700;
            color: white;
            font-size: 1rem;
            margin-bottom: 0.5rem;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
        }
        
        /* Premium buttons with gradient */
        .stButton > button {
            width: 100%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 14px 28px;
            font-size: 1.05rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 4px 20px rgba(102, 126, 234, 0.4);
            position: relative;
            overflow: hidden;
            font-family: 'Inter', sans-serif;
        }
        
        .stButton > button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
            transition: left 0.5s;
        }
        
        .stButton > button:hover::before {
            left: 100%;
        }
        
        .stButton > button:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 30px rgba(102, 126, 234, 0.6);
        }
        
        .stButton > button:active {
            transform: translateY(-1px);
        }
        
        /* Alert messages with icons */
        .stSuccess {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            border-radius: 12px;
            padding: 1rem 1.25rem;
            border: none;
            box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
        }
        
        .stError {
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
            color: white;
            border-radius: 12px;
            padding: 1rem 1.25rem;
            border: none;
            box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3);
        }
        
        .stWarning {
            background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
            color: white;
            border-radius: 12px;
            padding: 1rem 1.25rem;
            border: none;
            box-shadow: 0 4px 15px rgba(245, 158, 11, 0.3);
        }
        
        .stInfo {
            background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%);
            color: white;
            border-radius: 12px;
            padding: 1rem 1.25rem;
            border: none;
            box-shadow: 0 4px 15px rgba(6, 182, 212, 0.3);
        }
        
        /* Glassmorphic sidebar */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(51, 65, 85, 0.95) 100%);
            backdrop-filter: blur(20px);
            border-right: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        [data-testid="stSidebar"] .stMarkdown {
            color: #f1f5f9;
        }
        
        [data-testid="stSidebar"] .stRadio > label {
            color: #f1f5f9;
            font-weight: 600;
        }
        
        /* User info badge with glassmorphism */
        .user-badge {
            background: rgba(99, 102, 241, 0.2);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 1.25rem;
            margin-bottom: 1.5rem;
            border: 1px solid rgba(99, 102, 241, 0.3);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }
        
        .user-name {
            font-weight: 700;
            color: #ffffff;
            font-size: 1.15rem;
            margin-bottom: 0.25rem;
        }
        
        .user-email {
            color: rgba(255, 255, 255, 0.8);
            font-size: 0.9rem;
        }
        
        /* Metrics styling */
        [data-testid="stMetricValue"] {
            font-size: 1.8rem;
            font-weight: 700;
            color: #667eea;
        }
        
        /* Hide Streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 10px;
            height: 10px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(255, 255, 255, 0.1);
        }
        
        ::-webkit-scrollbar-thumb {
            background: rgba(102, 126, 234, 0.5);
            border-radius: 5px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: rgba(102, 126, 234, 0.7);
        }
        
        /* Form styling */
        .stForm {
            background: transparent;
            border: none;
            padding: 0;
        }
        
        /* Expander styling */
        .streamlit-expanderHeader {
            background: rgba(102, 126, 234, 0.1);
            border-radius: 12px;
            font-weight: 600;
        }
        
        </style>
    """, unsafe_allow_html=True)

def show_login_page():
    """Display the login page"""
    apply_premium_styles()
    
    # Logo/Header with enhanced styling
    st.markdown('''
        <div style="text-align: center; margin-bottom: 3rem;">
            <div style="display: inline-block; background: rgba(255, 255, 255, 0.15); 
                        backdrop-filter: blur(10px); padding: 1.5rem 3rem; 
                        border-radius: 20px; border: 1px solid rgba(255, 255, 255, 0.2);
                        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2); margin-bottom: 1rem;">
                <h1 class="login-header" style="margin: 0;">🚀 TallyAI</h1>
            </div>
            <p class="login-subtitle">AI-Powered ERP Analytics Platform</p>
            <p style="color: rgba(255, 255, 255, 0.8); font-size: 0.95rem; margin-top: 0.5rem;">
                Intelligent insights • Predictive analytics • Smart automation
            </p>
        </div>
    ''', unsafe_allow_html=True)
    
    # Center the login form
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # Toggle between login and signup
        tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign Up"])
        
        with tab1:
            show_login_form()
        
        with tab2:
            show_signup_form()
    
    # Enhanced Footer
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown('''
        <div style="text-align: center; margin-top: 3rem;">
            <div style="display: inline-block; background: rgba(255, 255, 255, 0.1); 
                        backdrop-filter: blur(10px); padding: 1rem 2rem; 
                        border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.15);">
                <p style="color: rgba(255, 255, 255, 0.9); font-size: 0.9rem; margin: 0;">
                    🔒 Secure & Encrypted | 🤖 AI-Powered | 📊 Real-time Analytics
                </p>
                <p style="color: rgba(255, 255, 255, 0.7); font-size: 0.85rem; margin: 0.5rem 0 0 0;">
                    © 2024 TallyAI - Intelligent Business Analytics Platform
                </p>
            </div>
        </div>
    ''', unsafe_allow_html=True)

def show_login_form():
    """Display login form"""
    db = AuthDB()
    
    st.markdown('<p style="text-align: center; color: rgba(255, 255, 255, 0.9); margin-bottom: 1.5rem; font-weight: 500; text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);">Welcome back! Please login to your account</p>', unsafe_allow_html=True)
    
    with st.form("login_form"):
        username = st.text_input("👤 Username", placeholder="Enter your username", label_visibility="visible")
        password = st.text_input("🔒 Password", type="password", placeholder="Enter your password", label_visibility="visible")
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit = st.form_submit_button("🚀 Login to Dashboard", use_container_width=True)
        
        if submit:
            if username and password:
                success, user_data = db.verify_user(username, password)
                if success:
                    st.session_state.authenticated = True
                    st.session_state.user = user_data
                    save_session()
                    st.success("✅ Login successful!")
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password")
            else:
                st.warning("⚠️ Please enter both username and password")

def show_signup_form():
    """Display signup form"""
    db = AuthDB()
    
    st.markdown('<p style="text-align: center; color: rgba(255, 255, 255, 0.9); margin-bottom: 1.5rem; font-weight: 500; text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);">Create your account and start analyzing</p>', unsafe_allow_html=True)
    
    with st.form("signup_form"):
        full_name = st.text_input("👤 Full Name", placeholder="John Doe", label_visibility="visible")
        email = st.text_input("📧 Email Address", placeholder="john@example.com", label_visibility="visible")
        username = st.text_input("🆔 Username", placeholder="Choose a unique username", label_visibility="visible")
        password = st.text_input("🔒 Password", type="password", placeholder="Minimum 6 characters", label_visibility="visible")
        confirm_password = st.text_input("🔐 Confirm Password", type="password", placeholder="Re-enter your password", label_visibility="visible")
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit = st.form_submit_button("✨ Create Account", use_container_width=True)
        
        if submit:
            if not all([full_name, email, username, password, confirm_password]):
                st.warning("⚠️ Please fill in all fields")
            elif password != confirm_password:
                st.error("❌ Passwords do not match")
            elif len(password) < 6:
                st.warning("⚠️ Password must be at least 6 characters")
            else:
                success, message = db.create_user(username, password, email, full_name)
                if success:
                    st.success("✅ Account created! Please login.")
                else:
                    st.error(f"❌ {message}")

def show_user_info():
    """Display user info in sidebar"""
    if st.session_state.authenticated and st.session_state.user:
        user = st.session_state.user
        
        # Get initials for avatar
        full_name = user.get('full_name', user['username'])
        initials = ''.join([word[0].upper() for word in full_name.split()[:2]])
        
        st.sidebar.markdown(
            f'''
            <div class="user-badge">
                <div style="display: flex; align-items: center; gap: 1rem;">
                    <div style="width: 50px; height: 50px; border-radius: 50%; 
                                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                                display: flex; align-items: center; justify-content: center;
                                font-weight: 700; font-size: 1.2rem; color: white;
                                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);">
                        {initials}
                    </div>
                    <div style="flex: 1;">
                        <div class="user-name">{user.get('full_name', user['username'])}</div>
                        <div class="user-email">{user['email']}</div>
                    </div>
                </div>
            </div>
            ''',
            unsafe_allow_html=True
        )
        
        st.sidebar.markdown("<br>", unsafe_allow_html=True)
        
        if st.sidebar.button("🚪 Logout", use_container_width=True, type="primary"):
            clear_session()
            st.session_state.authenticated = False
            st.session_state.user = None
            st.rerun()

def require_auth(func):
    """Decorator to require authentication"""
    def wrapper(*args, **kwargs):
        init_session_state()
        
        if not st.session_state.authenticated:
            show_login_page()
            return None
        
        return func(*args, **kwargs)
    
    return wrapper
