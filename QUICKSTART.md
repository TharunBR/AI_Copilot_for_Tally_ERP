# Quick Start Guide

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

**Note:** Prophet installation may take a few minutes. If you encounter issues on Windows, you may need to install it separately:
```bash
pip install pystan==2.19.1.1
pip install prophet
```

## Running the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Using Your Data

Your datasets are already configured:
- ✅ `data/sales_data.xlsx` - 66 months of sales data
- ✅ `data/customer_data.csv` - 145 customers with RFM analysis
- ✅ `data/payment_data.csv` - 210 customer payment records

In the app sidebar:
1. Uncheck "Use Sample Data"
2. Select your data files from the dropdowns
3. Explore the 4 modules:
   - 📈 Sales Forecasting
   - 👥 Customer Segmentation
   - ⚠️ Credit Risk Scoring
   - 📊 Smart Dashboard

## Features

### 1. Sales Forecasting
- Predicts future sales for 7-90 days
- Shows confidence intervals
- Displays growth trends

### 2. Customer Segmentation
- Groups customers into 4 segments (Champions, Loyal, At Risk, Lost)
- Recommends discount strategies
- Visualizes purchase behavior

### 3. Credit Risk Scoring
- Scores customers 0-100 (higher = better)
- Categorizes: Excellent, Low Risk, Medium Risk, High Risk
- Recommends credit terms and monitoring frequency

### 4. Smart Dashboard
- Real-time KPIs
- Combined insights from all modules
- Visual analytics

## Troubleshooting

**Issue:** Prophet installation fails
**Solution:** Try installing with conda:
```bash
conda install -c conda-forge prophet
```

**Issue:** Data not loading
**Solution:** Check that your CSV/Excel files are in the `data/` folder and match the expected format (see `data/README.md`)

**Issue:** App crashes on startup
**Solution:** Make sure all dependencies are installed:
```bash
pip install -r requirements.txt --upgrade
```

## Next Steps

- Export more data from Tally ERP to improve predictions
- Customize the segmentation clusters (edit `models/customer_segmentation.py`)
- Adjust credit risk scoring weights (edit `models/credit_risk_scorer.py`)
- Add Phase 2 features (fraud detection, cash flow prediction, etc.)
