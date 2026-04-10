"""Quick test to verify all components work"""
from data.data_loader import DataLoader
from models.sales_forecaster import SalesForecaster
from models.customer_segmentation import CustomerSegmentation
from models.credit_risk_scorer import CreditRiskScorer

print("Testing data loading...")
loader = DataLoader()

# Test sales data
sales_data = loader.load_sales_data('sales_data.xlsx')
print(f"✓ Sales data loaded: {sales_data.shape}")

# Test customer data
customer_data = loader.load_customer_data('customer_data.csv')
print(f"✓ Customer data loaded: {customer_data.shape}")

# Test payment data
payment_data = loader.load_payment_data('payment_data.csv')
print(f"✓ Payment data loaded: {payment_data.shape}")

print("\nTesting models...")

# Test sales forecasting
forecaster = SalesForecaster()
forecaster.train(sales_data)
forecast = forecaster.forecast(periods=30)
print(f"✓ Sales forecasting works: {forecast.shape}")

# Test customer segmentation
segmenter = CustomerSegmentation(n_clusters=4)
segmented = segmenter.segment(customer_data)
print(f"✓ Customer segmentation works: {segmented['segment_label'].value_counts().to_dict()}")

# Test credit risk scoring
scorer = CreditRiskScorer()
risk_scored = scorer.calculate_risk_score(payment_data)
print(f"✓ Credit risk scoring works: {risk_scored['risk_category'].value_counts().to_dict()}")

print("\n✅ All tests passed! Ready to run: streamlit run app.py")
