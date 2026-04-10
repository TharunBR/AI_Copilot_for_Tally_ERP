import pandas as pd
import os

class DataLoader:
    """Load actual datasets from files"""
    
    def __init__(self, data_dir='data'):
        self.data_dir = data_dir
    
    def load_sales_data(self, filename='sales_data.csv'):
        """
        Load sales data for forecasting
        Expected columns: date, sales (or similar)
        """
        filepath = os.path.join(self.data_dir, filename)
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Sales data not found at {filepath}")
        
        # Try different file formats
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        elif filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(filepath)
        else:
            raise ValueError("Unsupported file format. Use CSV or Excel.")
        
        # Convert date column to datetime - check for various date column names
        date_cols = [col for col in df.columns if any(x in col.lower() for x in ['date', 'month', 'day', 'time', 'period'])]
        if date_cols:
            df[date_cols[0]] = pd.to_datetime(df[date_cols[0]])
            df = df.rename(columns={date_cols[0]: 'date'})
        else:
            raise ValueError(f"No date column found. Available columns: {df.columns.tolist()}")
        
        # Identify sales column
        sales_cols = [col for col in df.columns if any(x in col.lower() for x in ['sales', 'revenue', 'amount'])]
        if sales_cols and 'sales' not in df.columns:
            df = df.rename(columns={sales_cols[0]: 'sales'})
        elif 'sales' not in df.columns:
            raise ValueError(f"No sales column found. Available columns: {df.columns.tolist()}")
        
        # Ensure required columns exist
        if 'date' not in df.columns or 'sales' not in df.columns:
            raise ValueError(f"Required columns 'date' and 'sales' not found. Available: {df.columns.tolist()}")
        
        return df[['date', 'sales']]
    
    def load_customer_data(self, filename='customer_data.csv'):
        """
        Load customer transaction data for segmentation
        Expected columns: customer_id, total_purchases, total_amount, etc.
        """
        filepath = os.path.join(self.data_dir, filename)
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Customer data not found at {filepath}")
        
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        elif filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(filepath)
        else:
            raise ValueError("Unsupported file format. Use CSV or Excel.")
        
        # Standardize column names based on your data structure
        column_mapping = {}
        for col in df.columns:
            col_lower = col.lower()
            if 'customer' in col_lower or 'party' in col_lower:
                column_mapping[col] = 'customer_id'
            elif col_lower == 'frequency':
                column_mapping[col] = 'total_purchases'
            elif col_lower == 'monetary':
                column_mapping[col] = 'total_amount'
            elif col_lower == 'recency':
                column_mapping[col] = 'days_since_last_purchase'
        
        df = df.rename(columns=column_mapping)
        
        # Calculate derived columns if missing
        if 'avg_purchase_value' not in df.columns and 'total_amount' in df.columns and 'total_purchases' in df.columns:
            df['avg_purchase_value'] = df['total_amount'] / df['total_purchases'].replace(0, 1)
        
        # Ensure required columns exist
        required_cols = ['customer_id', 'total_purchases', 'total_amount', 'days_since_last_purchase']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}. Available: {df.columns.tolist()}")
        
        return df[['customer_id', 'total_purchases', 'total_amount', 'avg_purchase_value', 'days_since_last_purchase']]
    
    def load_payment_data(self, filename='payment_data.csv'):
        """
        Load payment behavior data for credit risk scoring
        Expected columns: customer_id, total_invoices, paid_on_time, avg_payment_delay_days, etc.
        """
        filepath = os.path.join(self.data_dir, filename)
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Payment data not found at {filepath}")
        
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        elif filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(filepath)
        else:
            raise ValueError("Unsupported file format. Use CSV or Excel.")
        
        # Standardize column names based on your data structure
        column_mapping = {}
        for col in df.columns:
            col_lower = col.lower()
            if 'customer' in col_lower or 'party' in col_lower:
                column_mapping[col] = 'customer_id'
            elif 'total_sales' in col_lower:
                column_mapping[col] = 'total_sales'
            elif 'total_receipts' in col_lower:
                column_mapping[col] = 'total_receipts'
            elif 'outstanding' in col_lower and 'balance' in col_lower:
                column_mapping[col] = 'outstanding_amount'
            elif 'payment_ratio' in col_lower:
                column_mapping[col] = 'payment_ratio'
            elif 'recency' in col_lower:
                column_mapping[col] = 'recency_days'
        
        df = df.rename(columns=column_mapping)
        
        # Calculate derived columns to match expected format
        if 'total_invoices' not in df.columns and 'total_sales' in df.columns:
            # Estimate total invoices (assuming average invoice of 10000)
            df['total_invoices'] = (abs(df['total_sales']) / 10000).clip(lower=1).fillna(1).astype(int)
        
        if 'paid_on_time' not in df.columns and 'payment_ratio' in df.columns and 'total_invoices' in df.columns:
            # Replace inf values with 1.0 (fully paid) and clip to valid range
            payment_ratio_clean = df['payment_ratio'].replace([float('inf'), float('-inf')], 1.0).fillna(0).clip(0, 1)
            df['paid_on_time'] = (payment_ratio_clean * df['total_invoices']).round().astype(int)
        
        if 'avg_payment_delay_days' not in df.columns and 'recency_days' in df.columns:
            # Use recency as proxy for payment delay
            df['avg_payment_delay_days'] = (df['recency_days'] / 10).fillna(0).clip(0, 365)  # Normalize and cap
        
        if 'credit_limit' not in df.columns and 'total_sales' in df.columns:
            # Estimate credit limit as 2x of total sales
            df['credit_limit'] = (abs(df['total_sales']) * 2).fillna(50000).clip(lower=10000)
        
        # Fill any remaining NaN values and handle inf
        df['outstanding_amount'] = df['outstanding_amount'].replace([float('inf'), float('-inf')], 0).fillna(0).abs()
        
        # Ensure required columns exist
        required_cols = ['customer_id', 'total_invoices', 'paid_on_time', 'avg_payment_delay_days', 'outstanding_amount', 'credit_limit']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}. Available: {df.columns.tolist()}")
        
        return df[required_cols]
    
    def get_available_files(self):
        """List all available data files"""
        files = os.listdir(self.data_dir)
        data_files = [f for f in files if f.endswith(('.csv', '.xlsx', '.xls'))]
        return data_files
