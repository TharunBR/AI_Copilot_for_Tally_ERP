# Dataset Format Guide

Place your actual datasets in this `data/` folder. The app supports CSV and Excel formats.

## Required Datasets

### 1. Sales Data (for Sales Forecasting)
**Filename:** `sales_data.csv` or `sales_data.xlsx`

**Required Columns:**
- `date` - Date of sales transaction (YYYY-MM-DD format)
- `sales` or `revenue` or `amount` - Sales value in ₹

**Example:**
```csv
date,sales
2024-01-01,15000
2024-01-02,18500
2024-01-03,16200
```

### 2. Customer Data (for Customer Segmentation)
**Filename:** `customer_data.csv` or `customer_data.xlsx`

**Required Columns:**
- `customer_id` - Unique customer identifier
- `total_purchases` - Total number of purchases
- `total_amount` - Total purchase amount in ₹
- `avg_purchase_value` - Average purchase value (optional, will be calculated)
- `days_since_last_purchase` - Days since last purchase

**Example:**
```csv
customer_id,total_purchases,total_amount,days_since_last_purchase
CUST001,25,125000,15
CUST002,10,45000,45
CUST003,50,350000,5
```

### 3. Payment Data (for Credit Risk Scoring)
**Filename:** `payment_data.csv` or `payment_data.xlsx`

**Required Columns:**
- `customer_id` - Unique customer identifier
- `total_invoices` - Total number of invoices
- `paid_on_time` - Number of invoices paid on time
- `avg_payment_delay_days` - Average payment delay in days
- `outstanding_amount` - Current outstanding amount in ₹
- `credit_limit` - Credit limit assigned in ₹

**Example:**
```csv
customer_id,total_invoices,paid_on_time,avg_payment_delay_days,outstanding_amount,credit_limit
CUST001,30,28,2.5,5000,100000
CUST002,20,15,15.0,25000,75000
CUST003,50,50,0.0,0,200000
```

## Exporting from Tally ERP

1. **Sales Data:** Export from Sales Register or Daybook
2. **Customer Data:** Export from Outstanding Reports with transaction summary
3. **Payment Data:** Export from Receivables Aging Report

## Notes

- Column names are flexible - the app will auto-detect similar names
- Dates should be in standard format (YYYY-MM-DD preferred)
- All amounts should be numeric (no currency symbols)
- Missing values will be handled automatically
