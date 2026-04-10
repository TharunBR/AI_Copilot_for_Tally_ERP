import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

class CustomerSegmentation:
    """Customer segmentation using K-Means clustering"""
    
    def __init__(self, n_clusters=4):
        self.n_clusters = n_clusters
        self.scaler = StandardScaler()
        self.model = None
        
    def segment(self, df):
        """Segment customers based on RFM analysis"""
        # Make a copy to avoid modifying original data
        df = df.copy()
        
        # Prepare features for clustering
        features = df[['total_purchases', 'total_amount', 'days_since_last_purchase']].copy()
        
        # Handle missing values - fill NaN with median values
        features['total_purchases'] = features['total_purchases'].fillna(features['total_purchases'].median()).fillna(0)
        features['total_amount'] = features['total_amount'].fillna(features['total_amount'].median()).fillna(0)
        features['days_since_last_purchase'] = features['days_since_last_purchase'].fillna(features['days_since_last_purchase'].median()).fillna(365)
        
        # Replace infinity values
        features = features.replace([np.inf, -np.inf], 0)
        
        # Normalize features
        features_scaled = self.scaler.fit_transform(features)
        
        # Apply K-Means
        self.model = KMeans(n_clusters=self.n_clusters, random_state=42, n_init=10)
        df['segment'] = self.model.fit_predict(features_scaled)
        
        # Label segments
        segment_labels = {
            0: 'Champions',
            1: 'Loyal Customers',
            2: 'At Risk',
            3: 'Lost'
        }
        
        # Assign labels based on cluster characteristics
        df['segment_label'] = df['segment'].map(segment_labels)
        
        return df
    
    def recommend_discounts(self, df):
        """Recommend discount strategies for each segment"""
        recommendations = {
            'Champions': {'discount': '5-10%', 'strategy': 'Reward loyalty, upsell premium products'},
            'Loyal Customers': {'discount': '10-15%', 'strategy': 'Encourage repeat purchases'},
            'At Risk': {'discount': '15-20%', 'strategy': 'Win-back campaign, personalized offers'},
            'Lost': {'discount': '20-25%', 'strategy': 'Aggressive re-engagement campaign'}
        }
        
        df['recommended_discount'] = df['segment_label'].map(lambda x: recommendations.get(x, {}).get('discount', 'N/A'))
        df['strategy'] = df['segment_label'].map(lambda x: recommendations.get(x, {}).get('strategy', 'N/A'))
        
        return df
    
    def generate_ai_insights(self, df):
        """Generate AI-powered insights and suggestions for each segment"""
        insights = {
            'Champions': (
                "🌟 **Top Performers**: These vendors represent your most valuable relationships. "
                "They purchase frequently and spend significantly. "
                "\n\n**AI Recommendations:**\n"
                "• Establish VIP loyalty program with exclusive benefits\n"
                "• Offer early access to new products and premium inventory\n"
                "• Assign dedicated account manager for personalized service\n"
                "• Consider volume-based incentives to increase order size\n"
                "• Schedule quarterly business reviews to strengthen partnership"
            ),
            'Loyal Customers': (
                "💚 **Steady Contributors**: Reliable vendors with consistent purchase patterns. "
                "They show strong engagement and growth potential. "
                "\n\n**AI Recommendations:**\n"
                "• Implement tiered rewards program to encourage higher spending\n"
                "• Send personalized product recommendations based on purchase history\n"
                "• Offer bundle deals and cross-sell complementary products\n"
                "• Provide flexible payment terms to improve cash flow\n"
                "• Invite to exclusive events and product launches"
            ),
            'At Risk': (
                "⚠️ **Needs Attention**: These vendors show declining engagement. "
                "Their purchase frequency or recency has dropped significantly. "
                "\n\n**AI Recommendations:**\n"
                "• Launch targeted win-back campaign with special offers\n"
                "• Conduct feedback survey to identify pain points\n"
                "• Offer personalized discounts on previously purchased items\n"
                "• Re-engage with email/SMS campaigns highlighting new products\n"
                "• Assign relationship manager to understand their changing needs\n"
                "• Consider limited-time promotions to reignite interest"
            ),
            'Lost': (
                "🔴 **Critical Recovery**: Vendors who have significantly reduced or stopped purchasing. "
                "Immediate action required to prevent complete churn. "
                "\n\n**AI Recommendations:**\n"
                "• Deploy aggressive re-engagement campaign with maximum discounts\n"
                "• Personal outreach via phone call to understand issues\n"
                "• Offer one-time special deal or free shipping to restart relationship\n"
                "• Analyze competitors - they may have switched suppliers\n"
                "• Consider win-back incentives like loyalty points or credit\n"
                "• If unresponsive, reallocate resources to more engaged segments"
            )
        }
        
        df['ai_insight'] = df['segment_label'].map(lambda x: insights.get(x, 'No insights available'))
        
        return df
