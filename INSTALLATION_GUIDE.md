# 📦 Complete Installation Guide

## Prerequisites

### Required Software
- **Python 3.8 or higher** ([Download](https://www.python.org/downloads/))
- **pip** (comes with Python)
- **Git** (optional, for cloning)

### Check Your Installation
```bash
python --version
# Should show: Python 3.8.x or higher

pip --version
# Should show: pip 20.x or higher
```

---

## Installation Steps

### Step 1: Get the Project

#### Option A: Download ZIP
1. Download the project as ZIP
2. Extract to your desired location
3. Open terminal/command prompt in that folder

#### Option B: Clone with Git
```bash
git clone <repository-url>
cd <project-folder>
```

### Step 2: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt
```

This will install:
- ✅ Streamlit (Web framework)
- ✅ Pandas (Data manipulation)
- ✅ NumPy (Numerical computing)
- ✅ Scikit-learn (Machine learning)
- ✅ Prophet (Time series forecasting)
- ✅ Plotly (Interactive charts)
- ✅ Matplotlib & Seaborn (Visualization)

**Installation time**: ~2-5 minutes depending on your internet speed

### Step 3: Verify Installation

```bash
# Check if Streamlit is installed
streamlit --version

# Should show: Streamlit, version 1.28.0
```

---

## Running the App

### Option 1: Premium Version (Recommended)

#### Quick Start (Windows)
```bash
run_premium.bat
```

This will:
1. Create a demo user account
2. Start the premium app
3. Open in your browser automatically

#### Manual Start
```bash
# Create demo user
python create_demo_user.py

# Run premium app
streamlit run app_premium.py
```

**Login Credentials:**
- Username: `demo`
- Password: `demo123`

### Option 2: Standard Version

```bash
streamlit run app.py
```

No login required - direct access to all features.

---

## First Time Setup

### 1. Access the App
After running, the app will open at:
```
http://localhost:8501
```

If it doesn't open automatically, copy this URL into your browser.

### 2. Create Your Account (Premium)
1. Click the **"Sign Up"** tab
2. Fill in your details:
   - Full Name: Your name
   - Email: your@email.com
   - Username: Choose a username
   - Password: At least 6 characters
3. Click **"Create Account"**
4. Switch to **"Login"** tab
5. Enter your credentials
6. Start using the app!

### 3. Load Your Data
1. Place your CSV/Excel files in the `data/` folder
2. In the app sidebar, uncheck "Use Sample Data"
3. Select your files from the dropdowns
4. Start analyzing!

---

## Troubleshooting

### Issue: "Python not found"
**Solution:**
1. Install Python from [python.org](https://www.python.org/downloads/)
2. During installation, check "Add Python to PATH"
3. Restart your terminal/command prompt

### Issue: "pip not found"
**Solution:**
```bash
python -m ensurepip --upgrade
```

### Issue: "Module not found" errors
**Solution:**
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: Prophet installation fails
**Solution:**

**Windows:**
```bash
# Install Visual C++ Build Tools first
# Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/

# Then install Prophet
pip install prophet
```

**Alternative (if above fails):**
```bash
# Use conda instead
conda install -c conda-forge prophet
```

### Issue: Port 8501 already in use
**Solution:**
```bash
# Use a different port
streamlit run app_premium.py --server.port 8502
```

### Issue: Database locked
**Solution:**
```bash
# Close all instances of the app
# Delete the database file
del users.db  # Windows
rm users.db   # Mac/Linux

# Restart the app
python create_demo_user.py
streamlit run app_premium.py
```

### Issue: Charts not displaying
**Solution:**
1. Clear browser cache
2. Try a different browser (Chrome recommended)
3. Check internet connection (for CDN resources)

### Issue: Login not working
**Solution:**
1. Verify username and password are correct
2. Check if account was created successfully
3. Try creating a new account
4. Delete `users.db` and start fresh

---

## Configuration

### Change Port
```bash
streamlit run app_premium.py --server.port 8080
```

### Change Theme
Create `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"
```

### Disable Auto-Open Browser
```bash
streamlit run app_premium.py --server.headless true
```

---

## Data Setup

### Required Data Format

#### Sales Data (CSV/Excel)
```csv
date,sales
2024-01-01,50000
2024-01-02,52000
```

#### Customer Data (CSV)
```csv
customer_id,total_purchases,total_amount,avg_purchase_value,days_since_last_purchase
CUST001,10,50000,5000,5
```

#### Payment Data (CSV)
```csv
customer_id,outstanding_amount,days_overdue,payment_history_score
CUST001,10000,5,85
```

See `data/README.md` for detailed format specifications.

---

## Performance Optimization

### For Large Datasets

1. **Increase memory limit:**
```bash
streamlit run app_premium.py --server.maxUploadSize 500
```

2. **Use data sampling:**
```python
# In your code
df = pd.read_csv('large_file.csv', nrows=10000)
```

3. **Enable caching:**
Already enabled with `@st.cache_data` decorators

---

## Security Best Practices

### Production Deployment

1. **Change default credentials:**
   - Don't use demo/demo123 in production
   - Create strong passwords

2. **Use HTTPS:**
   - Deploy behind a reverse proxy (nginx)
   - Enable SSL certificates

3. **Backup database:**
```bash
# Regular backups
copy users.db users_backup.db  # Windows
cp users.db users_backup.db    # Mac/Linux
```

4. **Environment variables:**
```bash
# Store sensitive data in .env file
# Never commit .env to git
```

---

## Updating the App

### Update Dependencies
```bash
pip install -r requirements.txt --upgrade
```

### Update Streamlit
```bash
pip install streamlit --upgrade
```

### Check for Updates
```bash
pip list --outdated
```

---

## Uninstallation

### Remove Dependencies
```bash
pip uninstall -r requirements.txt -y
```

### Remove Project
Simply delete the project folder.

### Remove Database
Delete `users.db` file.

---

## Getting Help

### Documentation
- [README.md](README.md) - Project overview
- [AUTH_SETUP.md](AUTH_SETUP.md) - Authentication guide
- [PREMIUM_FEATURES.md](PREMIUM_FEATURES.md) - Feature comparison
- [QUICK_START_PREMIUM.md](QUICK_START_PREMIUM.md) - Quick start
- [SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md) - Architecture
- [WHATS_NEW.md](WHATS_NEW.md) - What's new

### Common Commands Reference

```bash
# Install dependencies
pip install -r requirements.txt

# Create demo user
python create_demo_user.py

# Run premium app
streamlit run app_premium.py

# Run standard app
streamlit run app.py

# Check Streamlit version
streamlit --version

# Clear Streamlit cache
streamlit cache clear

# View Streamlit config
streamlit config show
```

---

## Next Steps

1. ✅ Install Python and dependencies
2. ✅ Run the premium app
3. ✅ Create your account
4. ✅ Explore with sample data
5. ✅ Upload your business data
6. ✅ Generate insights
7. ✅ Make data-driven decisions

---

## System Requirements

### Minimum
- **OS**: Windows 10, macOS 10.14, Ubuntu 18.04
- **RAM**: 4 GB
- **Storage**: 500 MB free space
- **Python**: 3.8+

### Recommended
- **OS**: Windows 11, macOS 12+, Ubuntu 20.04+
- **RAM**: 8 GB or more
- **Storage**: 1 GB free space
- **Python**: 3.10+
- **Browser**: Chrome, Edge, Firefox (latest)

---

## Support

If you encounter any issues:

1. Check this guide's troubleshooting section
2. Review the documentation files
3. Check Python and package versions
4. Try with sample data first
5. Create an issue in the repository

---

**You're all set! Enjoy your TallyAI experience! 🚀**

Run `run_premium.bat` to get started now!
