# Vendor Table Update - Customer Segmentation

## What Was Added

A detailed vendor list table has been added to each customer segment in the **Customer Segmentation** module.

## Features

### Table Columns
- **Vendor ID**: Unique customer/vendor identifier
- **Total Purchases**: Number of transactions made
- **Total Amount (₹)**: Total revenue from this vendor
- **Avg Purchase (₹)**: Average transaction value
- **Days Since Last Purchase**: Recency metric

### Table Behavior
- Automatically sorted by Total Purchases (highest first)
- Currency values formatted with ₹ symbol and thousand separators
- Full-width responsive table
- Shows all vendors in each segment

## Segment Categories

Each segment now displays its vendor list:

1. **Champions** - Top performing vendors with high purchase frequency and value
2. **Loyal Customers** - Steady contributors with consistent patterns
3. **At Risk** - Vendors showing declining engagement
4. **Lost** - Vendors who have significantly reduced or stopped purchasing

## How to View

1. Run the premium app: `run_premium.bat`
2. Navigate to **👥 Customer Segmentation**
3. Expand any segment (Champions, Loyal Customers, At Risk, Lost)
4. Scroll down to see the **📋 Vendor List** table

## Example View

```
📌 Champions
┌─────────────────────────────────────────┐
│ 👥 Customers: 45                        │
│ 🛒 Avg Purchases: 38                    │
│ 💰 Avg Revenue: ₹285,450                │
│ 🎁 Discount: 5-10%                      │
└─────────────────────────────────────────┘

📋 Strategy: Reward loyalty, upsell premium products

🤖 AI Insight: [Detailed recommendations...]

───────────────────────────────────────────

📋 Vendor List (45 vendors)

| Vendor ID | Total Purchases | Total Amount (₹) | Avg Purchase (₹) | Days Since Last Purchase |
|-----------|----------------|------------------|------------------|-------------------------|
| CUST0023  | 48             | ₹425,890         | ₹8,872           | 5                       |
| CUST0156  | 47             | ₹398,234         | ₹8,473           | 12                      |
| ...       | ...            | ...              | ...              | ...                     |
```

## Benefits

✅ Quick identification of specific vendors in each category
✅ Easy to export or reference vendor IDs for targeted campaigns
✅ Sortable data for prioritizing outreach
✅ Complete visibility into segment composition
✅ Actionable data for sales and marketing teams
