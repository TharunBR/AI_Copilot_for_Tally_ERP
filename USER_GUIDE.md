# 👤 TallyAI Premium - Complete User Guide

## 📖 Table of Contents

1. [Getting Started](#getting-started)
2. [Login & Registration](#login--registration)
3. [Dashboard Overview](#dashboard-overview)
4. [Sales Forecasting](#sales-forecasting)
5. [Customer Segmentation](#customer-segmentation)
6. [Credit Risk Scoring](#credit-risk-scoring)
7. [Smart Dashboard](#smart-dashboard)
8. [Data Management](#data-management)
9. [Tips & Tricks](#tips--tricks)

---

## 🚀 Getting Started

### Step 1: Launch the App

**Windows (Easiest):**
```bash
run_premium.bat
```

**Manual:**
```bash
python create_demo_user.py
streamlit run app_premium.py
```

### Step 2: Access in Browser

The app will open automatically at:
```
http://localhost:8501
```

If not, copy this URL into your browser.

### Step 3: Login

**Demo Account:**
- Username: `demo`
- Password: `demo123`

**Or create your own account** (see next section)

---

## 🔐 Login & Registration

### Creating Your Account

1. **Click "Sign Up" Tab**
   ```
   ┌─────────────────────────┐
   │  🔐 Login  📝 Sign Up  │ ← Click here
   └─────────────────────────┘
   ```

2. **Fill in Your Details**
   - **Full Name**: Your full name
   - **Email**: your@email.com
   - **Username**: Choose a unique username
   - **Password**: At least 6 characters
   - **Confirm Password**: Same as above

3. **Click "Create Account"**
   - ✅ Success: "Account created! Please login."
   - ❌ Error: Check the error message

4. **Switch to Login Tab**
   ```
   ┌─────────────────────────┐
   │  🔐 Login  📝 Sign Up  │ ← Click here
   └─────────────────────────┘
   ```

5. **Enter Your Credentials**
   - Username: Your username
   - Password: Your password

6. **Click "Login"**
   - ✅ Success: Dashboard loads
   - ❌ Error: Check username/password

### Logging Out

1. Look at the **sidebar** (left side)
2. Find your **user profile badge**:
   ```
   ┌─────────────────────┐
   │ 👤 Your Name        │
   │ 📧 your@email.com   │
   └─────────────────────┘
   ```
3. Click **"🚪 Logout"** button below
4. You'll return to login screen

---

## 📊 Dashboard Overview

### After Login

You'll see:

```
┌─────────────────────────────────────────────────────────┐
│  🚀 Welcome back, [Your Name]!                          │
│  Your AI-Powered Business Intelligence Platform         │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  [Main content area with analytics]                     │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### Sidebar Navigation

```
┌─────────────────────┐
│ 👤 Your Name        │
│ 📧 your@email.com   │
├─────────────────────┤
│ 📊 Navigation       │
│ • Sales Forecasting │
│ • Customer Segment  │
│ • Credit Risk       │
│ • Smart Dashboard   │
├─────────────────────┤
│ 💾 Data Source      │
│ ☑ Use Sample Data   │
├─────────────────────┤
│ [🚪 Logout]         │
└─────────────────────┘
```

---

## 📈 Sales Forecasting

### Purpose
Predict future sales using AI-powered time-series analysis.

### How to Use

1. **Select Module**
   - Click "📈 Sales Forecasting" in sidebar

2. **Choose Forecast Period**
   ```
   ○ 3 Months  ○ 6 Months  ○ 12 Months
   ```
   - Click your preferred duration

3. **View Historical Data**
   - See past sales trends
   - Interactive chart with zoom
   - Key metrics displayed

4. **Analyze Forecast**
   - Future sales predictions
   - Confidence intervals (95%)
   - Growth percentage
   - Monthly breakdown

### Understanding the Charts

**Historical Sales Chart:**
- **Blue line**: Your actual sales
- **Shaded area**: Sales volume
- **Controls**: Zoom, pan, reset

**Forecast Chart:**
- **Purple line**: Predicted sales
- **Shaded area**: Confidence range
- **Upper bound**: Best case
- **Lower bound**: Worst case

### Key Metrics

```
┌──────────────┬──────────────┬──────────────┬──────────────┐
│ 💰 Total     │ 📊 Average   │ 📈 Peak      │ 📉 Lowest    │
│ Sales        │ Sales        │ Sales        │ Sales        │
└──────────────┴──────────────┴──────────────┴──────────────┘
```

### Tips
- ✅ Use 3 months for short-term planning
- ✅ Use 6 months for quarterly planning
- ✅ Use 12 months for annual budgets
- ✅ Check confidence intervals for risk

---

## 👥 Customer Segmentation

### Purpose
Group customers based on purchase behavior for targeted marketing.

### How to Use

1. **Select Module**
   - Click "👥 Customer Segmentation" in sidebar

2. **View Segment Distribution**
   - Pie chart shows customer groups
   - Each segment has unique characteristics

3. **Analyze Segments**
   - Click on each segment expander
   - View detailed insights

### Customer Segments

**Typical Segments:**

1. **💎 VIP Customers**
   - High purchase frequency
   - High spending
   - Recent activity
   - **Strategy**: Loyalty rewards

2. **⭐ Loyal Customers**
   - Regular purchases
   - Moderate spending
   - Consistent activity
   - **Strategy**: Engagement programs

3. **🎯 Potential Customers**
   - Low frequency
   - Good spending
   - Recent activity
   - **Strategy**: Increase engagement

4. **⚠️ At-Risk Customers**
   - Inactive
   - Low spending
   - Long time since purchase
   - **Strategy**: Win-back campaigns

### Understanding Each Segment

Click on a segment to see:

```
┌─────────────────────────────────────────────┐
│ 📌 VIP Customers                            │
├─────────────────────────────────────────────┤
│ 👥 Customers: 25                            │
│ 🛒 Avg Purchases: 15                        │
│ 💰 Avg Revenue: ₹75,000                     │
│ 🎁 Discount: 15%                            │
├─────────────────────────────────────────────┤
│ 📋 Strategy: Offer premium services         │
├─────────────────────────────────────────────┤
│ 🤖 AI Insight: These customers drive 40%    │
│    of revenue. Maintain engagement...       │
├─────────────────────────────────────────────┤
│ 📋 Vendor List                              │
│ [Table with customer details]               │
└─────────────────────────────────────────────┘
```

### Tips
- ✅ Focus on VIP customers first
- ✅ Create targeted campaigns per segment
- ✅ Monitor segment changes monthly
- ✅ Use AI insights for strategy

---

## ⚠️ Credit Risk Scoring

### Purpose
Evaluate customer payment reliability and manage credit risk.

### How to Use

1. **Select Module**
   - Click "⚠️ Credit Risk Scoring" in sidebar

2. **View Risk Distribution**
   - Bar chart shows risk categories
   - Histogram shows score distribution

3. **Review High-Risk Customers**
   - Table lists customers needing attention
   - Sorted by risk score

### Risk Categories

**4 Risk Levels:**

1. **🟢 Excellent (80-100)**
   - Perfect payment history
   - No overdue amounts
   - **Action**: Increase credit limit

2. **🟡 Low Risk (60-79)**
   - Good payment history
   - Minimal delays
   - **Action**: Standard terms

3. **🟠 Medium Risk (40-59)**
   - Some payment delays
   - Moderate overdue
   - **Action**: Monitor closely

4. **🔴 High Risk (0-39)**
   - Frequent delays
   - High overdue amounts
   - **Action**: Restrict credit

### Understanding Risk Scores

**Factors Considered:**
- Outstanding amount
- Days overdue
- Payment history
- Transaction frequency

**Risk Score Formula:**
```
Risk Score = 100 - (
    Outstanding Amount Weight +
    Days Overdue Weight +
    Payment History Weight
)
```

### Credit Recommendations

For each customer, you'll see:

```
┌─────────────────────────────────────────────┐
│ Customer: CUST001                           │
│ Risk Score: 35 (High Risk)                  │
│ Outstanding: ₹50,000                        │
│ Days Overdue: 45                            │
├─────────────────────────────────────────────┤
│ Recommended Credit Days: 7                  │
│ Monitoring Frequency: Weekly                │
│ Credit Increase: Not Recommended            │
└─────────────────────────────────────────────┘
```

### Tips
- ✅ Review high-risk customers weekly
- ✅ Set credit limits based on scores
- ✅ Monitor medium-risk customers monthly
- ✅ Reward excellent customers

---

## 📊 Smart Dashboard

### Purpose
Get a quick overview of all key business metrics.

### How to Use

1. **Select Module**
   - Click "📊 Smart Dashboard" in sidebar

2. **View KPIs**
   - Top row shows key metrics
   - Quick snapshot of business health

3. **Analyze Trends**
   - Sales trend chart (90 days)
   - Customer segment distribution
   - Risk overview

### Key Performance Indicators

```
┌──────────────┬──────────────┬──────────────┬──────────────┐
│ 💰 Total     │ 👥 Total     │ 📊 Avg       │ ⚠️ High      │
│ Sales (YTD)  │ Customers    │ Purchase     │ Risk %       │
│ ₹2,500,000   │ 150          │ ₹16,667      │ 12.5%        │
└──────────────┴──────────────┴──────────────┴──────────────┘
```

### Charts

**Sales Trend (Last 90 Days):**
- Line chart showing daily sales
- Identify patterns and anomalies
- Zoom to specific periods

**Customer Segments:**
- Pie chart of segment distribution
- Quick view of customer mix

**Credit Risk Distribution:**
- Bar chart of risk categories
- Monitor overall portfolio health

### Tips
- ✅ Check dashboard daily
- ✅ Look for unusual patterns
- ✅ Compare with previous periods
- ✅ Use for quick decisions

---

## 💾 Data Management

### Using Sample Data

**Default Option:**
1. Check "Use Sample Data" in sidebar
2. App generates demo data automatically
3. Perfect for testing and learning

**Sample Data Includes:**
- 365 days of sales data
- 100 customers
- Payment history

### Using Your Own Data

**Step 1: Prepare Your Files**

Place CSV/Excel files in `data/` folder:
- `sales_data.csv` or `.xlsx`
- `customer_data.csv`
- `payment_data.csv`

**Step 2: Format Your Data**

**Sales Data:**
```csv
date,sales
2024-01-01,50000
2024-01-02,52000
```

**Customer Data:**
```csv
customer_id,total_purchases,total_amount,avg_purchase_value,days_since_last_purchase
CUST001,10,50000,5000,5
```

**Payment Data:**
```csv
customer_id,outstanding_amount,days_overdue,payment_history_score
CUST001,10000,5,85
```

**Step 3: Load Your Data**

1. Uncheck "Use Sample Data"
2. Select your files from dropdowns
3. App loads and validates data
4. Start analyzing!

### Data Requirements

**Sales Data:**
- ✅ Date column (YYYY-MM-DD)
- ✅ Sales/Revenue column (numeric)
- ✅ At least 30 days of data

**Customer Data:**
- ✅ Customer ID (unique)
- ✅ Purchase metrics (numeric)
- ✅ At least 10 customers

**Payment Data:**
- ✅ Customer ID (matches customer data)
- ✅ Payment metrics (numeric)
- ✅ At least 10 records

### Tips
- ✅ Start with sample data
- ✅ Test with small dataset first
- ✅ Check data formats carefully
- ✅ Keep backups of original files

---

## 💡 Tips & Tricks

### Performance Tips

1. **Use Caching**
   - Data is cached automatically
   - Reload only when data changes

2. **Optimize Data Size**
   - Use last 1-2 years of data
   - Remove unnecessary columns

3. **Close Unused Tabs**
   - Keep only one browser tab open
   - Improves performance

### Security Tips

1. **Strong Passwords**
   - Use at least 8 characters
   - Mix letters, numbers, symbols

2. **Regular Logout**
   - Logout when done
   - Especially on shared computers

3. **Backup Database**
   ```bash
   copy users.db users_backup.db
   ```

### Analysis Tips

1. **Sales Forecasting**
   - Compare multiple periods
   - Check confidence intervals
   - Consider seasonality

2. **Customer Segmentation**
   - Review segments monthly
   - Track segment changes
   - Adjust strategies accordingly

3. **Credit Risk**
   - Monitor high-risk weekly
   - Review medium-risk monthly
   - Update credit terms regularly

### Workflow Tips

1. **Daily Routine**
   - Check Smart Dashboard
   - Review high-risk customers
   - Monitor sales trends

2. **Weekly Routine**
   - Update sales forecast
   - Review customer segments
   - Follow up on high-risk

3. **Monthly Routine**
   - Analyze segment changes
   - Update credit policies
   - Review overall performance

---

## 🎯 Common Workflows

### Workflow 1: Monthly Business Review

1. Login to dashboard
2. Check Smart Dashboard KPIs
3. Review Sales Forecast (3 months)
4. Analyze Customer Segments
5. Check Credit Risk Distribution
6. Make strategic decisions

### Workflow 2: Credit Management

1. Go to Credit Risk Scoring
2. Review high-risk customers
3. Check outstanding amounts
4. Update credit terms
5. Set monitoring frequency
6. Follow up weekly

### Workflow 3: Marketing Campaign

1. Go to Customer Segmentation
2. Select target segment
3. Review AI insights
4. Plan campaign strategy
5. Set discount levels
6. Track results

---

## 🆘 Quick Help

### Can't Login?
- Check username/password
- Try "Sign Up" if new user
- Delete `users.db` to reset

### No Data Showing?
- Check "Use Sample Data"
- Verify file formats
- Check file locations

### Charts Not Loading?
- Refresh browser
- Clear cache
- Check internet connection

### App Running Slow?
- Close other tabs
- Restart the app
- Check data size

---

## 📞 Need More Help?

### Documentation
- [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) - Setup
- [QUICK_START_PREMIUM.md](QUICK_START_PREMIUM.md) - Quick start
- [AUTH_SETUP.md](AUTH_SETUP.md) - Authentication
- [PREMIUM_FEATURES.md](PREMIUM_FEATURES.md) - Features

### Support
- Check troubleshooting sections
- Review documentation
- Try with sample data first

---

**Happy Analyzing! 📊**

*Your data-driven decisions start here!*
