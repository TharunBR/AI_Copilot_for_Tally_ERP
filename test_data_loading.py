"""Test data loading and credit risk scoring without Prophet"""
from data.data_loader import DataLoader
from models.customer_segmentation import CustomerSegmentation
from models.credit_risk_scorer import CreditRiskScorer

print("Testing data loading...")
loader = DataLoader()

# Test sales data
sales_data = loader.load_sales_data('sales_data.xlsx')
print(f"✓ Sales data loaded: {sales_data.shape}")
print(f"  Columns: {sales_data.columns.tolist()}")

# Test customer data
customer_data = loader.load_customer_data('customer_data.csv')
print(f"✓ Customer data loaded: {customer_data.shape}")
print(f"  Columns: {customer_data.columns.tolist()}")

# Test payment data
payment_data = loader.load_payment_data('payment_data.csv')
print(f"✓ Payment data loaded: {payment_data.shape}")
print(f"  Columns: {payment_data.columns.tolist()}")

print("\nTesting models (without Prophet)...")

# Test customer segmentation
segmenter = CustomerSegmentation(n_clusters=4)
segmented = segmenter.segment(customer_data)
print(f"✓ Customer segmentation works:")
print(f"  {segmented['segment_label'].value_counts().to_dict()}")

# Test credit risk scoring
scorer = CreditRiskScorer()
risk_scored = scorer.calculate_risk_score(payment_data)
risk_scored = scorer.recommend_credit_terms(risk_scored)
print(f"✓ Credit risk scoring works:")
print(f"  {risk_scored['risk_category'].value_counts().to_dict()}")

# Test the groupby operation that was failing
print("\nTesting groupby operation...")
risk_scored_copy = risk_scored.copy()
risk_scored_copy['risk_category'] = risk_scored_copy['risk_category'].astype(str)
avg_credit_days = risk_scored_copy.groupby('risk_category')['recommended_credit_days'].mean()
print(f"✓ Groupby works: {avg_credit_days.to_dict()}")

print("\n✅ All data loading and model tests passed!")
print("\nTo run the full app, install dependencies first:")
print("  pip install -r requirements.txt")
print("Then run:")
print("  streamlit run app.py")
