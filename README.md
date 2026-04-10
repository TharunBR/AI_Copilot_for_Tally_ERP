# 🚀 TallyAI - AI-Powered ERP Analytics Platform

An intelligent extension for Tally ERP that provides predictive analytics, customer intelligence, and risk assessment for SMEs.

## ✨ Two Versions Available

### 🎨 Premium Version (NEW!)
**Minimalistic premium UI with secure authentication**
- 🔐 User login/logout system
- 💾 SQLite database for user management
- 🎨 Modern gradient design with glass-morphism
- ✨ Smooth animations and premium styling
- 👤 User profile management

**Quick Start:**
```bash
# Windows
run_premium.bat

# Or manually
python create_demo_user.py
streamlit run app_premium.py
```

**Demo Credentials:**
- Username: `demo`
- Password: `demo123`

See [AUTH_SETUP.md](AUTH_SETUP.md) for detailed authentication documentation.

### 📊 Standard Version
**Simple, straightforward analytics dashboard**
```bash
streamlit run app.py
```

## Features

1. **📈 Sales Forecasting** - Predict future product demand using time-series models
2. **👥 Customer Segmentation** - Group customers based on purchase behavior with AI insights
3. **⚠️ Credit Risk Scoring** - Evaluate customer payment reliability
4. **📊 Smart Dashboard** - Real-time visualization of insights

## Setup

```bash
pip install -r requirements.txt
```

## Usage

### With Your Own Data

1. Place your datasets in the `data/` folder:
   - `sales_data.csv` - Sales transactions with date and amount
   - `customer_data.csv` - Customer purchase behavior
   - `payment_data.csv` - Payment history and credit info

2. Run the app:
```bash
streamlit run app.py
```

3. Uncheck "Use Sample Data" in the sidebar and select your files

See `data/README.md` for detailed dataset format requirements.

### With Sample Data

Just run the app - it will generate sample data automatically:
```bash
streamlit run app.py
```

## Project Structure

- `app.py` - Main Streamlit dashboard
- `models/` - ML models for forecasting, segmentation, and risk scoring
- `data/` - Sample data and data processing utilities
- `utils/` - Helper functions
