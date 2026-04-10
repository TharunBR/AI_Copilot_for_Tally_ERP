# 🏗️ System Architecture - Premium TallyAI

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER BROWSER                         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    STREAMLIT FRONTEND                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Authentication Layer                     │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │   Login    │  │  Sign Up   │  │   Logout   │    │  │
│  │  └────────────┘  └────────────┘  └────────────┘    │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Session Management                       │  │
│  │  • st.session_state.authenticated                    │  │
│  │  • st.session_state.user                             │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           Analytics Dashboard (Protected)             │  │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────┐ │  │
│  │  │  Sales   │ │ Customer │ │  Credit  │ │  Smart │ │  │
│  │  │Forecast  │ │ Segment  │ │   Risk   │ │  Dash  │ │  │
│  │  └──────────┘ └──────────┘ └──────────┘ └────────┘ │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      BACKEND LAYER                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              auth_db.py (Database)                    │  │
│  │  • create_user()                                      │  │
│  │  • verify_user()                                      │  │
│  │  • hash_password()                                    │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              users.db (SQLite)                        │  │
│  │  • User credentials                                   │  │
│  │  • Profile information                                │  │
│  │  • Login timestamps                                   │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              ML Models Layer                          │  │
│  │  ┌──────────────┐ ┌──────────────┐ ┌─────────────┐  │  │
│  │  │    Prophet   │ │   K-Means    │ │   Custom    │  │  │
│  │  │  Forecaster  │ │  Clustering  │ │ Risk Scorer │  │  │
│  │  └──────────────┘ └──────────────┘ └─────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Data Layer                               │  │
│  │  • CSV/Excel files                                    │  │
│  │  • Sample data generators                             │  │
│  │  • Data loaders                                       │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## Authentication Flow

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ▼
┌─────────────────────┐
│ User visits app     │
└────┬────────────────┘
     │
     ▼
┌─────────────────────┐      NO      ┌──────────────────┐
│ Authenticated?      │─────────────▶│  Show Login Page │
└────┬────────────────┘              └────┬─────────────┘
     │ YES                                 │
     │                                     ▼
     │                            ┌──────────────────┐
     │                            │ User enters      │
     │                            │ credentials      │
     │                            └────┬─────────────┘
     │                                 │
     │                                 ▼
     │                            ┌──────────────────┐
     │                            │ Verify with DB   │
     │                            └────┬─────────────┘
     │                                 │
     │                    ┌────────────┴────────────┐
     │                    │                         │
     │                 VALID                    INVALID
     │                    │                         │
     │                    ▼                         ▼
     │           ┌──────────────────┐    ┌──────────────────┐
     │           │ Create session   │    │ Show error msg   │
     │           │ Set authenticated│    │ Stay on login    │
     │           └────┬─────────────┘    └──────────────────┘
     │                │
     │◀───────────────┘
     │
     ▼
┌─────────────────────┐
│ Show Dashboard      │
│ with user info      │
└────┬────────────────┘
     │
     ▼
┌─────────────────────┐
│ User interacts      │
│ with features       │
└────┬────────────────┘
     │
     ▼
┌─────────────────────┐      YES     ┌──────────────────┐
│ Logout clicked?     │─────────────▶│ Clear session    │
└────┬────────────────┘              │ Show login page  │
     │ NO                             └──────────────────┘
     │
     └──────────────────┐
                        │
                        ▼
                   ┌─────────┐
                   │   END   │
                   └─────────┘
```

---

## Data Flow

```
┌──────────────┐
│  User Input  │
└──────┬───────┘
       │
       ▼
┌──────────────────────┐
│  Data Loader         │
│  • CSV/Excel reader  │
│  • Sample generator  │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  Data Processing     │
│  • Cleaning          │
│  • Validation        │
│  • Transformation    │
└──────┬───────────────┘
       │
       ├─────────────────────┬─────────────────────┬──────────────────┐
       │                     │                     │                  │
       ▼                     ▼                     ▼                  ▼
┌─────────────┐    ┌─────────────────┐   ┌──────────────┐   ┌──────────────┐
│   Prophet   │    │    K-Means      │   │    Risk      │   │   Plotly     │
│  Forecaster │    │   Clustering    │   │   Scorer     │   │   Charts     │
└─────┬───────┘    └────────┬────────┘   └──────┬───────┘   └──────┬───────┘
      │                     │                    │                  │
      └─────────────────────┴────────────────────┴──────────────────┘
                                    │
                                    ▼
                          ┌──────────────────┐
                          │  Visualization   │
                          │  • Charts        │
                          │  • Metrics       │
                          │  • Tables        │
                          └────────┬─────────┘
                                   │
                                   ▼
                          ┌──────────────────┐
                          │  User Dashboard  │
                          └──────────────────┘
```

---

## File Structure

```
project/
│
├── app.py                      # Standard version (no auth)
├── app_premium.py              # Premium version (with auth)
│
├── auth_db.py                  # Database operations
├── auth_ui.py                  # Authentication UI
├── create_demo_user.py         # Demo user creator
│
├── models/
│   ├── sales_forecaster.py     # Prophet-based forecasting
│   ├── customer_segmentation.py # K-Means clustering
│   └── credit_risk_scorer.py   # Risk calculation
│
├── data/
│   ├── data_loader.py          # Data loading utilities
│   ├── data_generator.py       # Sample data generation
│   ├── customer_data.csv       # Customer dataset
│   ├── sales_data.xlsx         # Sales dataset
│   └── payment_data.csv        # Payment dataset
│
├── users.db                    # SQLite database (auto-created)
│
├── requirements.txt            # Python dependencies
├── setup.bat                   # Setup script
├── run_premium.bat             # Premium launcher
│
└── Documentation/
    ├── README.md
    ├── AUTH_SETUP.md
    ├── PREMIUM_FEATURES.md
    ├── QUICK_START_PREMIUM.md
    ├── WHATS_NEW.md
    └── SYSTEM_ARCHITECTURE.md  # This file
```

---

## Component Interaction

```
┌─────────────────────────────────────────────────────────────┐
│                      app_premium.py                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  import auth_ui                                       │  │
│  │  • init_session_state()                              │  │
│  │  • show_login_page()                                 │  │
│  │  • show_user_info()                                  │  │
│  │  • apply_premium_styles()                            │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  import models                                        │  │
│  │  • SalesForecaster                                   │  │
│  │  • CustomerSegmentation                              │  │
│  │  • CreditRiskScorer                                  │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  import data                                          │  │
│  │  • DataLoader                                        │  │
│  │  • generate_sample_data()                            │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                        auth_ui.py                            │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  import auth_db                                       │  │
│  │  • AuthDB()                                          │  │
│  │  • create_user()                                     │  │
│  │  • verify_user()                                     │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                        auth_db.py                            │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  import sqlite3                                       │  │
│  │  import hashlib                                       │  │
│  │  • Database operations                               │  │
│  │  • Password hashing                                  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## Security Layers

```
┌─────────────────────────────────────────────────────────────┐
│                    SECURITY LAYERS                           │
│                                                              │
│  Layer 1: Input Validation                                  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • Email format check                                 │  │
│  │  • Password length validation                         │  │
│  │  • Username uniqueness                                │  │
│  │  • SQL injection prevention                           │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  Layer 2: Password Security                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • SHA-256 hashing                                    │  │
│  │  • No plain text storage                              │  │
│  │  • Secure comparison                                  │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  Layer 3: Session Management                                │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • Streamlit session state                            │  │
│  │  • Automatic session clearing                         │  │
│  │  • Secure logout                                      │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  Layer 4: Database Security                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • Parameterized queries                              │  │
│  │  • Unique constraints                                 │  │
│  │  • Transaction management                             │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  Layer 5: Access Control                                    │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • Authentication required                            │  │
│  │  • Protected routes                                   │  │
│  │  • Session validation                                 │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    LOCAL DEPLOYMENT                          │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Windows Machine                                      │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Python 3.8+                                    │  │  │
│  │  │  ├── Streamlit                                  │  │  │
│  │  │  ├── Pandas, NumPy                              │  │  │
│  │  │  ├── Scikit-learn                               │  │  │
│  │  │  ├── Prophet                                    │  │  │
│  │  │  └── Plotly                                     │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  │                                                        │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  SQLite Database (users.db)                    │  │  │
│  │  │  • Lightweight                                  │  │  │
│  │  │  • No server required                           │  │  │
│  │  │  • File-based                                   │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  │                                                        │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Browser (localhost:8501)                      │  │  │
│  │  │  • Chrome/Edge/Firefox                          │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                   CLOUD DEPLOYMENT (Future)                  │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Streamlit Cloud / Heroku / AWS                       │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Web Server                                     │  │  │
│  │  │  • Public URL                                   │  │  │
│  │  │  • HTTPS enabled                                │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  │                                                        │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  PostgreSQL / MySQL                            │  │  │
│  │  │  • Production database                          │  │  │
│  │  │  • Scalable                                     │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## Performance Optimization

```
┌─────────────────────────────────────────────────────────────┐
│                  CACHING STRATEGY                            │
│                                                              │
│  @st.cache_data                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • Data loading (CSV/Excel)                           │  │
│  │  • Sample data generation                             │  │
│  │  • Model training results                             │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  Session State                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • User authentication status                         │  │
│  │  • User profile data                                  │  │
│  │  • UI state (show_signup, etc.)                       │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  Database Connection Pooling                                │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • Reuse connections                                  │  │
│  │  • Quick queries (<5ms)                               │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## Error Handling

```
┌─────────────────────────────────────────────────────────────┐
│                    ERROR FLOW                                │
│                                                              │
│  User Action                                                │
│       │                                                      │
│       ▼                                                      │
│  Try Block                                                  │
│       │                                                      │
│       ├──────────────┬──────────────┬──────────────┐       │
│       │              │              │              │       │
│       ▼              ▼              ▼              ▼       │
│  Auth Error    Data Error    Model Error    DB Error      │
│       │              │              │              │       │
│       ▼              ▼              ▼              ▼       │
│  Show Login    Fallback to   Show Error    Retry/Fail     │
│  Error Msg     Sample Data   Message        Message        │
│       │              │              │              │       │
│       └──────────────┴──────────────┴──────────────┘       │
│                      │                                      │
│                      ▼                                      │
│              Log Error (Optional)                          │
│                      │                                      │
│                      ▼                                      │
│              Continue Execution                            │
└─────────────────────────────────────────────────────────────┘
```

---

## Scalability Considerations

### Current (Single User / Small Team)
- ✅ SQLite database
- ✅ Local file storage
- ✅ In-memory caching
- ✅ Single server instance

### Future (Multi-User / Enterprise)
- 🔄 PostgreSQL/MySQL database
- 🔄 Cloud storage (S3/Azure)
- 🔄 Redis caching
- 🔄 Load balancing
- 🔄 Horizontal scaling

---

This architecture provides a solid foundation for a secure, scalable, and maintainable analytics platform!
