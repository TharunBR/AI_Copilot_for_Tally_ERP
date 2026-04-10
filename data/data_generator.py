import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sample_sales_data(n_days=365):
    """Generate sample sales data for demonstration"""
    start_date = datetime.now() - timedelta(days=n_days)
    dates = [start_date + timedelta(days=i) for i in range(n_days)]
    
    # Generate sales with trend and seasonality
    trend = np.linspace(1000, 1500, n_days)
    seasonality = 200 * np.sin(np.linspace(0, 4*np.pi, n_days))
    noise = np.random.normal(0, 50, n_days)
    sales = trend + seasonality + noise
    
    df = pd.DataFrame({
        'date': dates,
        'sales': np.maximum(sales, 0)
    })
    return df

def generate_sample_customer_data(n_customers=200):
    """Generate sample customer transaction data"""
    customers = []
    for i in range(n_customers):
        customer_id = f"CUST{i+1:04d}"
        total_purchases = np.random.randint(1, 50)
        total_amount = np.random.uniform(5000, 500000)
        avg_purchase = total_amount / total_purchases
        days_since_last = np.random.randint(1, 365)
        
        customers.append({
            'customer_id': customer_id,
            'total_purchases': total_purchases,
            'total_amount': total_amount,
            'avg_purchase_value': avg_purchase,
            'days_since_last_purchase': days_since_last
        })
    
    return pd.DataFrame(customers)

def generate_sample_payment_data(n_customers=200):
    """Generate sample payment behavior data for credit scoring"""
    payments = []
    for i in range(n_customers):
        customer_id = f"CUST{i+1:04d}"
        total_invoices = np.random.randint(5, 100)
        paid_on_time = np.random.randint(0, total_invoices)
        avg_delay = np.random.uniform(0, 30)
        outstanding_amount = np.random.uniform(0, 100000)
        credit_limit = np.random.uniform(50000, 500000)
        
        payments.append({
            'customer_id': customer_id,
            'total_invoices': total_invoices,
            'paid_on_time': paid_on_time,
            'avg_payment_delay_days': avg_delay,
            'outstanding_amount': outstanding_amount,
            'credit_limit': credit_limit
        })
    
    return pd.DataFrame(payments)
