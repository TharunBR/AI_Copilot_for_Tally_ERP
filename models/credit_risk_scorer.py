import pandas as pd
import numpy as np

class CreditRiskScorer:
    """Credit risk scoring system for customers"""
    
    def calculate_risk_score(self, df):
        """Calculate credit risk score (0-100, higher is better)"""
        df = df.copy()
        
        # Payment reliability score (0-40 points)
        df['payment_reliability'] = (df['paid_on_time'] / df['total_invoices'].replace(0, 1)) * 40
        df['payment_reliability'] = df['payment_reliability'].clip(0, 40)
        
        # Payment delay score (0-30 points)
        df['delay_score'] = np.maximum(0, 30 - df['avg_payment_delay_days'])
        df['delay_score'] = df['delay_score'].clip(0, 30)
        
        # Credit utilization score (0-30 points)
        df['utilization_ratio'] = df['outstanding_amount'] / df['credit_limit'].replace(0, 1)
        df['utilization_score'] = np.maximum(0, 30 * (1 - df['utilization_ratio']))
        df['utilization_score'] = df['utilization_score'].clip(0, 30)
        
        # Total risk score
        df['risk_score'] = (
            df['payment_reliability'] + 
            df['delay_score'] + 
            df['utilization_score']
        ).clip(0, 100)
        
        # Risk category - convert to string to avoid categorical dtype issues
        df['risk_category'] = pd.cut(
            df['risk_score'],
            bins=[0, 40, 60, 80, 100],
            labels=['High Risk', 'Medium Risk', 'Low Risk', 'Excellent']
        ).astype(str)
        
        return df
    
    def recommend_credit_terms(self, df):
        """Recommend credit terms based on risk score"""
        def get_terms(risk_category):
            terms = {
                'Excellent': {'credit_days': 60, 'credit_increase': 'Approved', 'monitoring': 'Quarterly'},
                'Low Risk': {'credit_days': 45, 'credit_increase': 'Consider', 'monitoring': 'Monthly'},
                'Medium Risk': {'credit_days': 30, 'credit_increase': 'Hold', 'monitoring': 'Bi-weekly'},
                'High Risk': {'credit_days': 15, 'credit_increase': 'Denied', 'monitoring': 'Weekly'}
            }
            return terms.get(str(risk_category), terms['High Risk'])
        
        df['recommended_credit_days'] = df['risk_category'].apply(lambda x: get_terms(x)['credit_days'])
        df['credit_increase_status'] = df['risk_category'].apply(lambda x: get_terms(x)['credit_increase'])
        df['monitoring_frequency'] = df['risk_category'].apply(lambda x: get_terms(x)['monitoring'])
        
        return df
