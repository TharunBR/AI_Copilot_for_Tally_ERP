import pandas as pd
import numpy as np
from prophet import Prophet

class SalesForecaster:
    """Sales forecasting using Facebook Prophet"""
    
    def __init__(self):
        self.model = None
        
    def train(self, df):
        """Train the forecasting model"""
        # Prophet requires 'ds' and 'y' columns
        prophet_df = df.rename(columns={'date': 'ds', 'sales': 'y'})
        
        self.model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False
        )
        self.model.fit(prophet_df)
        
    def forecast(self, periods=30):
        """Forecast future sales"""
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")
        
        future = self.model.make_future_dataframe(periods=periods)
        forecast = self.model.predict(future)
        
        return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]
