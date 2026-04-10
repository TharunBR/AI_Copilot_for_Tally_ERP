import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
from data.data_loader import DataLoader
from data.data_generator import generate_sample_sales_data, generate_sample_customer_data, generate_sample_payment_data
from models.sales_forecaster import SalesForecaster
from models.customer_segmentation import CustomerSegmentation
from models.credit_risk_scorer import CreditRiskScorer

# Page config
st.set_page_config(
    page_title="TallyAI - AI-Powered ERP Analytics",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply modern styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Main app styling with vibrant gradient */
    .stApp {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 50%, #ff9a9e 100%);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Header styling with vibrant gradient */
    .main-header {
        background: linear-gradient(135deg, #ee7752 0%, #e73c7e 50%, #23a6d5 100%);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(238, 119, 82, 0.4);
        text-align: center;
    }
    
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
    }
    
    .main-header p {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1.1rem;
        margin: 0.5rem 0 0 0;
    }
    
    /* Vibrant sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, 
            rgba(255, 255, 255, 0.95) 0%, 
            rgba(255, 255, 255, 0.98) 100%);
        backdrop-filter: blur(20px);
        border-right: 2px solid rgba(238, 119, 82, 0.2);
        box-shadow: 4px 0 20px rgba(0, 0, 0, 0.1);
    }
    
    [data-testid="stSidebar"]::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(180deg, 
            rgba(238, 119, 82, 0.08) 0%, 
            rgba(231, 60, 126, 0.08) 50%, 
            rgba(35, 166, 213, 0.08) 100%);
        z-index: -1;
        pointer-events: none;
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: #1e293b;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3 {
        color: #1e293b;
        background: linear-gradient(135deg, #ee7752, #e73c7e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Radio buttons in sidebar with vibrant styling */
    [data-testid="stSidebar"] .stRadio > label {
        color: #1e293b;
        font-weight: 700;
        font-size: 1.1rem;
    }
    
    [data-testid="stSidebar"] .stRadio > div {
        background: linear-gradient(135deg, rgba(238, 119, 82, 0.1), rgba(231, 60, 126, 0.1));
        padding: 1rem;
        border-radius: 12px;
        border: 2px solid rgba(238, 119, 82, 0.2);
    }
    
    /* Metric cards with vibrant gradient */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #ee7752 0%, #e73c7e 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Metric container styling */
    [data-testid="stMetric"] {
        background: white;
        padding: 1.5rem;
        border-radius: 16px;
        border: 2px solid rgba(238, 119, 82, 0.15);
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04), 0 4px 12px rgba(238, 119, 82, 0.08);
        transition: all 0.3s ease;
    }
    
    [data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08), 0 8px 24px rgba(238, 119, 82, 0.15);
        border-color: rgba(238, 119, 82, 0.3);
    }
    
    [data-testid="stMetricLabel"] {
        font-weight: 600;
        color: #475569;
        font-size: 0.95rem;
    }
    
    /* Enhanced cards/containers */
    .element-container {
        background: white;
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04), 0 4px 16px rgba(0, 0, 0, 0.06);
        margin-bottom: 1.5rem;
        border: 1px solid rgba(238, 119, 82, 0.1);
        transition: all 0.3s ease;
    }
    
    .element-container:hover {
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08), 0 8px 24px rgba(238, 119, 82, 0.12);
        transform: translateY(-2px);
    }
    
    /* Plotly charts */
    .js-plotly-plot {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }
    
    /* Enhanced dataframes */
    .dataframe {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        border: 1px solid rgba(238, 119, 82, 0.15);
    }
    
    /* Dataframe headers */
    .dataframe thead tr th {
        background: linear-gradient(135deg, rgba(238, 119, 82, 0.1), rgba(231, 60, 126, 0.1)) !important;
        color: #1e293b !important;
        font-weight: 700 !important;
        padding: 1rem !important;
        border-bottom: 2px solid rgba(238, 119, 82, 0.3) !important;
    }
    
    /* Dataframe rows */
    .dataframe tbody tr {
        transition: background-color 0.2s ease;
    }
    
    .dataframe tbody tr:hover {
        background-color: rgba(238, 119, 82, 0.05) !important;
    }
    
    .dataframe tbody tr td {
        padding: 0.875rem 1rem !important;
        border-bottom: 1px solid rgba(0, 0, 0, 0.05) !important;
    }
    
    /* Alternating row colors */
    .dataframe tbody tr:nth-child(even) {
        background-color: rgba(0, 0, 0, 0.02);
    }
    
    /* Enhanced expanders with clean styling */
    .streamlit-expanderHeader {
        background: white;
        border-radius: 12px;
        font-weight: 700;
        font-size: 1.05rem;
        color: #1e293b;
        border: 2px solid rgba(238, 119, 82, 0.2);
        padding: 1.25rem 1.5rem !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        transition: all 0.3s ease;
        margin-bottom: 0.5rem;
    }
    
    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, rgba(238, 119, 82, 0.08) 0%, rgba(231, 60, 126, 0.08) 100%);
        border-color: rgba(238, 119, 82, 0.4);
        box-shadow: 0 4px 12px rgba(238, 119, 82, 0.15);
        transform: translateX(4px);
    }
    
    /* Expander content */
    .streamlit-expanderContent {
        background: white;
        border: 2px solid rgba(238, 119, 82, 0.1);
        border-top: none;
        border-radius: 0 0 12px 12px;
        padding: 1.5rem !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
        margin-top: -0.5rem;
    }
    
    /* Buttons with vibrant gradient */
    .stButton > button {
        background: linear-gradient(135deg, #ee7752 0%, #e73c7e 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(238, 119, 82, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(238, 119, 82, 0.6);
    }
    
    /* Selectbox with vibrant border */
    .stSelectbox > div > div {
        border-radius: 10px;
        border: 2px solid rgba(238, 119, 82, 0.3);
        background: white;
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:focus-within {
        border-color: #ee7752;
        box-shadow: 0 0 0 3px rgba(238, 119, 82, 0.2);
    }
    
    /* Checkbox with vibrant background */
    .stCheckbox {
        background: rgba(238, 119, 82, 0.08);
        padding: 0.75rem;
        border-radius: 8px;
        border: 1px solid rgba(238, 119, 82, 0.2);
    }
    
    /* Info boxes */
    .stInfo {
        background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%);
        color: white;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 15px rgba(6, 182, 212, 0.3);
    }
    
    .stSuccess {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Custom scrollbar with vibrant colors */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(0, 0, 0, 0.05);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #ee7752, #e73c7e);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #e73c7e, #ee7752);
    }
    
    /* Section headers */
    h1, h2, h3 {
        color: #1e293b;
        font-weight: 700;
    }
    
    /* Spinner with vibrant color */
    .stSpinner > div {
        border-top-color: #ee7752 !important;
    }
    
    /* Text input fields */
    .stTextInput > div > div > input {
        border: 2px solid rgba(238, 119, 82, 0.2);
        border-radius: 10px;
        padding: 0.75rem 1rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #ee7752;
        box-shadow: 0 0 0 3px rgba(238, 119, 82, 0.15);
    }
    
    /* Radio buttons */
    .stRadio > div {
        background: white;
        padding: 1rem;
        border-radius: 12px;
        border: 2px solid rgba(238, 119, 82, 0.15);
    }
    
    /* Info/Success boxes with cleaner design */
    .stInfo, .stSuccess, .stWarning, .stError {
        border-radius: 12px;
        padding: 1.25rem 1.5rem;
        border: none;
        font-weight: 500;
    }
    
    </style>
""", unsafe_allow_html=True)

# Title with custom styling
st.markdown("""
    <div class="main-header">
        <h1>🚀 TallyAI - AI-Powered ERP Analytics</h1>
        <p>Intelligent Business Insights & Predictive Analytics</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.header("Navigation")
page = st.sidebar.radio("Select Module", [
    "📈 Sales Forecasting",
    "👥 Customer Segmentation",
    "⚠️ Credit Risk Scoring",
    "📊 Smart Dashboard"
])

# Data source selection
st.sidebar.markdown("---")
st.sidebar.header("Data Source")
data_loader = DataLoader()
available_files = data_loader.get_available_files()

use_sample_data = st.sidebar.checkbox("Use Sample Data", value=len(available_files) == 0)

if not use_sample_data and len(available_files) > 0:
    st.sidebar.subheader("Select Your Datasets")
    
    # Sales data file
    sales_files = [f for f in available_files if any(x in f.lower() for x in ['sales', 'revenue'])]
    if not sales_files:
        sales_files = available_files
    sales_file = st.sidebar.selectbox("Sales Data", sales_files, key='sales')
    
    # Customer data file
    customer_files = [f for f in available_files if any(x in f.lower() for x in ['customer', 'client'])]
    if not customer_files:
        customer_files = available_files
    customer_file = st.sidebar.selectbox("Customer Data", customer_files, key='customer')
    
    # Payment data file
    payment_files = [f for f in available_files if any(x in f.lower() for x in ['payment', 'credit', 'invoice'])]
    if not payment_files:
        payment_files = available_files
    payment_file = st.sidebar.selectbox("Payment Data", payment_files, key='payment')

# Load data
@st.cache_data
def load_data(use_sample, sales_f=None, customer_f=None, payment_f=None):
    if use_sample:
        sales_df = generate_sample_sales_data()
        customer_df = generate_sample_customer_data()
        payment_df = generate_sample_payment_data()
        return sales_df, customer_df, payment_df, "sample"
    else:
        try:
            loader = DataLoader()
            sales_df = loader.load_sales_data(sales_f)
            customer_df = loader.load_customer_data(customer_f)
            payment_df = loader.load_payment_data(payment_f)
            return sales_df, customer_df, payment_df, "actual"
        except Exception as e:
            st.error(f"Error loading data: {str(e)}")
            st.info("Falling back to sample data...")
            sales_df = generate_sample_sales_data()
            customer_df = generate_sample_customer_data()
            payment_df = generate_sample_payment_data()
            return sales_df, customer_df, payment_df, "sample"

if use_sample_data:
    sales_data, customer_data, payment_data, data_source = load_data(True)
else:
    sales_data, customer_data, payment_data, data_source = load_data(
        False, sales_file, customer_file, payment_file
    )

# Show data source indicator
if data_source == "actual":
    st.sidebar.success("✅ Using your datasets")
else:
    st.sidebar.info("ℹ️ Using sample data")

# Sales Forecasting Page
if page == "📈 Sales Forecasting":
    st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
                    padding: 1.5rem; border-radius: 16px; margin-bottom: 2rem;
                    border-left: 4px solid #667eea;">
            <h2 style="margin: 0; color: #1e293b;">📈 Sales Forecasting</h2>
            <p style="margin: 0.5rem 0 0 0; color: #64748b;">Predict future sales using advanced time-series analysis and AI</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Forecast period selection with enhanced styling
    st.markdown("""
        <div style="background: white; padding: 1.5rem; border-radius: 12px; 
                    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05); margin-bottom: 1.5rem;">
            <h3 style="margin: 0 0 1rem 0; color: #1e293b; font-size: 1.2rem;">🎯 Select Forecast Period</h3>
        </div>
    """, unsafe_allow_html=True)
    
    forecast_period = st.radio(
        "Choose forecast duration:",
        options=["3 Months", "6 Months", "12 Months"],
        horizontal=True,
        label_visibility="collapsed"
    )
    
    # Convert to days
    period_mapping = {
        "3 Months": 90,
        "6 Months": 180,
        "12 Months": 365
    }
    forecast_days = period_mapping[forecast_period]
    
    # Train model and forecast
    with st.spinner("Training forecasting model..."):
        forecaster = SalesForecaster()
        forecaster.train(sales_data)
        forecast = forecaster.forecast(periods=forecast_days)
    
    # Separate historical and forecast data
    forecast_future = forecast.tail(forecast_days)
    
    # Historical Data Graph
    st.markdown("""
        <h3 style="color: #1e293b; font-weight: 700; margin: 2rem 0 1rem 0; 
                   padding-bottom: 0.5rem; border-bottom: 3px solid #667eea;">
            📊 Historical Sales Data
        </h3>
    """, unsafe_allow_html=True)
    fig_historical = go.Figure()
    
    fig_historical.add_trace(go.Scatter(
        x=sales_data['date'],
        y=sales_data['sales'],
        mode='lines+markers',
        name='Historical Sales',
        line=dict(color='#1f77b4', width=2),
        marker=dict(size=4)
    ))
    
    fig_historical.update_layout(
        title=f"Historical Sales Trend ({len(sales_data)} data points)",
        xaxis_title="Date",
        yaxis_title="Sales (₹)",
        hovermode='x unified',
        height=400,
        showlegend=True,
        xaxis=dict(
            rangeselector=dict(
                buttons=list([
                    dict(count=1, label="1M", step="month", stepmode="backward"),
                    dict(count=3, label="3M", step="month", stepmode="backward"),
                    dict(count=6, label="6M", step="month", stepmode="backward"),
                    dict(count=1, label="1Y", step="year", stepmode="backward"),
                    dict(step="all", label="All")
                ]),
                bgcolor="#E8E8E8",
                activecolor="#FF6B35",
                font=dict(color="#000000", size=12),
                bordercolor="#999999",
                borderwidth=1
            ),
            rangeslider=dict(visible=False),
            type="date"
        )
    )
    
    st.plotly_chart(fig_historical, use_container_width=True)
    
    # Historical Summary Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        total_historical = sales_data['sales'].sum()
        st.metric("Total Historical Sales", f"₹{total_historical:,.0f}")
    with col2:
        avg_historical = sales_data['sales'].mean()
        st.metric("Average Sales", f"₹{avg_historical:,.0f}")
    with col3:
        max_sales = sales_data['sales'].max()
        st.metric("Peak Sales", f"₹{max_sales:,.0f}")
    with col4:
        min_sales = sales_data['sales'].min()
        st.metric("Lowest Sales", f"₹{min_sales:,.0f}")
    
    st.markdown("---")
    
    # Forecast Data Graph
    st.markdown(f"""
        <h3 style="color: #1e293b; font-weight: 700; margin: 2rem 0 1rem 0; 
                   padding-bottom: 0.5rem; border-bottom: 3px solid #764ba2;">
            🔮 Sales Forecast - Next {forecast_period}
        </h3>
    """, unsafe_allow_html=True)
    fig_forecast = go.Figure()
    
    # Forecast line
    fig_forecast.add_trace(go.Scatter(
        x=forecast_future['ds'],
        y=forecast_future['yhat'],
        mode='lines+markers',
        name='Forecasted Sales',
        line=dict(color='#ff7f0e', width=3),
        marker=dict(size=5)
    ))
    
    # Confidence interval
    fig_forecast.add_trace(go.Scatter(
        x=forecast_future['ds'],
        y=forecast_future['yhat_upper'],
        mode='lines',
        line=dict(width=0),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    fig_forecast.add_trace(go.Scatter(
        x=forecast_future['ds'],
        y=forecast_future['yhat_lower'],
        mode='lines',
        fill='tonexty',
        line=dict(width=0),
        name='Confidence Interval (95%)',
        fillcolor='rgba(255,127,14,0.2)',
        hoverinfo='skip'
    ))
    
    fig_forecast.update_layout(
        title=f"Forecasted Sales for Next {forecast_period}",
        xaxis_title="Date",
        yaxis_title="Forecasted Sales (₹)",
        hovermode='x unified',
        height=400,
        showlegend=True,
        xaxis=dict(
            rangeselector=dict(
                buttons=list([
                    dict(count=1, label="1M", step="month", stepmode="backward"),
                    dict(count=3, label="3M", step="month", stepmode="backward"),
                    dict(step="all", label="All")
                ]),
                bgcolor="#E8E8E8",
                activecolor="#FF6B35",
                font=dict(color="#000000", size=12),
                bordercolor="#999999",
                borderwidth=1
            ),
            rangeslider=dict(visible=False),
            type="date"
        )
    )
    
    st.plotly_chart(fig_forecast, use_container_width=True)
    
    # Forecast Summary Metrics
    st.subheader("Forecast Summary")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_forecast = forecast_future['yhat'].sum()
        st.metric(f"Total Forecast ({forecast_period})", f"₹{total_forecast:,.0f}")
    
    with col2:
        avg_forecast = forecast_future['yhat'].mean()
        st.metric("Avg Forecasted Sales", f"₹{avg_forecast:,.0f}")
    
    with col3:
        # Compare forecast to recent historical data (last 90 days) for more accurate growth
        recent_days = min(90, len(sales_data))
        recent_avg = sales_data['sales'].tail(recent_days).mean()
        growth = ((forecast_future['yhat'].mean() / recent_avg) - 1) * 100
        st.metric("Growth vs Recent", f"{growth:+.1f}%", 
                 help=f"Compared to last {recent_days} days average")
    
    with col4:
        max_forecast = forecast_future['yhat'].max()
        st.metric("Peak Forecast", f"₹{max_forecast:,.0f}")
    
    # Monthly breakdown
    st.subheader("Monthly Forecast Breakdown")
    forecast_future_copy = forecast_future.copy()
    forecast_future_copy['month'] = pd.to_datetime(forecast_future_copy['ds']).dt.to_period('M')
    monthly_forecast = forecast_future_copy.groupby('month')['yhat'].sum().reset_index()
    monthly_forecast['month'] = monthly_forecast['month'].astype(str)
    
    fig_monthly = px.bar(
        monthly_forecast,
        x='month',
        y='yhat',
        title=f"Monthly Forecast Breakdown - {forecast_period}",
        labels={'month': 'Month', 'yhat': 'Forecasted Sales (₹)'},
        color='yhat',
        color_continuous_scale='Blues'
    )
    
    st.plotly_chart(fig_monthly, use_container_width=True)

# Customer Segmentation Page
elif page == "👥 Customer Segmentation":
    st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(5, 150, 105, 0.1) 100%);
                    padding: 1.5rem; border-radius: 16px; margin-bottom: 2rem;
                    border-left: 4px solid #10b981;">
            <h2 style="margin: 0; color: #1e293b;">👥 Customer Segmentation & Loyalty Insights</h2>
            <p style="margin: 0.5rem 0 0 0; color: #64748b;">Group customers based on purchase behavior with AI-powered recommendations</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Segment customers
    segmenter = CustomerSegmentation(n_clusters=4)
    segmented_data = segmenter.segment(customer_data)
    segmented_data = segmenter.recommend_discounts(segmented_data)
    segmented_data = segmenter.generate_ai_insights(segmented_data)
    
    # Clean data for visualization - ensure no NaN values in plot parameters
    segmented_data.loc[:, 'avg_purchase_value'] = segmented_data['avg_purchase_value'].fillna(0).replace([np.inf, -np.inf], 0)
    segmented_data.loc[:, 'total_purchases'] = segmented_data['total_purchases'].fillna(0).replace([np.inf, -np.inf], 0)
    segmented_data.loc[:, 'total_amount'] = segmented_data['total_amount'].fillna(0).replace([np.inf, -np.inf], 0)
    
    # Segment distribution
    col1, col2 = st.columns(2)
    
    with col1:
        segment_counts = segmented_data['segment_label'].value_counts()
        fig = px.pie(
            values=segment_counts.values,
            names=segment_counts.index,
            title="Customer Segment Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Segment characteristics
        fig = px.scatter(
            segmented_data,
            x='total_purchases',
            y='total_amount',
            color='segment_label',
            size='avg_purchase_value',
            hover_data=['customer_id'],
            title="Customer Segments (Purchase Behavior)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Segment details with vendor names and AI insights
    st.subheader("Segment Insights with Vendor Details")
    for segment in segmented_data['segment_label'].unique():
        with st.expander(f"📌 {segment}"):
            segment_df = segmented_data[segmented_data['segment_label'] == segment]
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Customers", len(segment_df))
            with col2:
                st.metric("Avg Purchases", f"{segment_df['total_purchases'].mean():.0f}")
            with col3:
                st.metric("Avg Revenue", f"₹{segment_df['total_amount'].mean():,.0f}")
            with col4:
                discount = segment_df['recommended_discount'].iloc[0]
                st.metric("Recommended Discount", discount)
            
            st.markdown(f"**Strategy:** {segment_df['strategy'].iloc[0]}")
            
            # AI Insights
            st.markdown("---")
            st.markdown("### 🤖 AI Insights & Recommendations")
            ai_insight = segment_df['ai_insight'].iloc[0]
            st.info(ai_insight)
            
            # Vendor list with details
            st.markdown("### 📋 Vendor List")
            vendor_display = segment_df[['customer_id', 'total_purchases', 'total_amount', 
                                        'days_since_last_purchase', 'recommended_discount']].copy()
            vendor_display.columns = ['Vendor Name', 'Total Purchases', 'Total Amount (₹)', 
                                     'Days Since Last Purchase', 'Discount']
            vendor_display['Total Amount (₹)'] = vendor_display['Total Amount (₹)'].apply(lambda x: f"₹{x:,.0f}")
            
            st.dataframe(vendor_display, use_container_width=True, hide_index=True)

# Credit Risk Scoring Page
elif page == "⚠️ Credit Risk Scoring":
    st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(220, 38, 38, 0.1) 100%);
                    padding: 1.5rem; border-radius: 16px; margin-bottom: 2rem;
                    border-left: 4px solid #ef4444;">
            <h2 style="margin: 0; color: #1e293b;">⚠️ Dynamic Customer Credit Risk Scoring</h2>
            <p style="margin: 0.5rem 0 0 0; color: #64748b;">Evaluate customer payment behavior and reliability with intelligent risk assessment</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Calculate risk scores
    scorer = CreditRiskScorer()
    risk_data = scorer.calculate_risk_score(payment_data)
    risk_data = scorer.recommend_credit_terms(risk_data)
    
    # Risk distribution
    col1, col2 = st.columns(2)
    
    with col1:
        risk_counts = risk_data['risk_category'].value_counts()
        fig = px.bar(
            x=risk_counts.index,
            y=risk_counts.values,
            title="Credit Risk Distribution",
            labels={'x': 'Risk Category', 'y': 'Number of Customers'},
            color=risk_counts.index,
            color_discrete_map={
                'Excellent': 'green',
                'Low Risk': 'lightgreen',
                'Medium Risk': 'orange',
                'High Risk': 'red'
            }
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.histogram(
            risk_data,
            x='risk_score',
            nbins=20,
            title="Risk Score Distribution",
            labels={'risk_score': 'Risk Score', 'count': 'Customers'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # High risk customers
    st.subheader("⚠️ High Risk Customers (Immediate Attention Required)")
    high_risk = risk_data[risk_data['risk_category'] == 'High Risk'].sort_values('risk_score')
    
    if len(high_risk) > 0:
        st.dataframe(
            high_risk[['customer_id', 'risk_score', 'outstanding_amount', 
                      'recommended_credit_days', 'monitoring_frequency']].head(10),
            use_container_width=True
        )
    else:
        st.success("No high-risk customers found!")
    
    # Credit recommendations
    st.subheader("Credit Term Recommendations")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Convert category to string for groupby operations
        risk_data_copy = risk_data.copy()
        risk_data_copy['risk_category'] = risk_data_copy['risk_category'].astype(str)
        avg_credit_days = risk_data_copy.groupby('risk_category')['recommended_credit_days'].mean().sort_values(ascending=False)
        st.write("**Avg Credit Days by Risk**")
        st.dataframe(avg_credit_days)
    
    with col2:
        credit_increase = risk_data['credit_increase_status'].value_counts()
        st.write("**Credit Increase Status**")
        st.dataframe(credit_increase)
    
    with col3:
        monitoring = risk_data['monitoring_frequency'].value_counts()
        st.write("**Monitoring Frequency**")
        st.dataframe(monitoring)

# Smart Dashboard Page
elif page == "📊 Smart Dashboard":
    st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(6, 182, 212, 0.1) 0%, rgba(8, 145, 178, 0.1) 100%);
                    padding: 1.5rem; border-radius: 16px; margin-bottom: 2rem;
                    border-left: 4px solid #06b6d4;">
            <h2 style="margin: 0; color: #1e293b;">📊 Smart Business Dashboard</h2>
            <p style="margin: 0.5rem 0 0 0; color: #64748b;">Real-time overview of all AI insights and key performance indicators</p>
        </div>
    """, unsafe_allow_html=True)
    
    # KPIs
    st.subheader("Key Performance Indicators")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_sales = sales_data['sales'].sum()
        st.metric("Total Sales (YTD)", f"₹{total_sales:,.0f}")
    
    with col2:
        total_customers = len(customer_data)
        st.metric("Total Customers", total_customers)
    
    with col3:
        avg_purchase = customer_data['avg_purchase_value'].mean()
        st.metric("Avg Purchase Value", f"₹{avg_purchase:,.0f}")
    
    with col4:
        scorer = CreditRiskScorer()
        risk_data = scorer.calculate_risk_score(payment_data)
        high_risk_pct = (len(risk_data[risk_data['risk_category'] == 'High Risk']) / len(risk_data)) * 100
        st.metric("High Risk Customers", f"{high_risk_pct:.1f}%")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Sales trend
        fig = px.line(
            sales_data.tail(90),
            x='date',
            y='sales',
            title="Sales Trend (Last 90 Days)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Customer segments
        segmenter = CustomerSegmentation(n_clusters=4)
        segmented_data = segmenter.segment(customer_data)
        segment_counts = segmented_data['segment_label'].value_counts()
        
        fig = px.pie(
            values=segment_counts.values,
            names=segment_counts.index,
            title="Customer Segments"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Risk overview
    st.subheader("Credit Risk Overview")
    risk_counts = risk_data['risk_category'].value_counts()
    fig = px.bar(
        x=risk_counts.index,
        y=risk_counts.values,
        title="Credit Risk Distribution",
        color=risk_counts.index,
        color_discrete_map={
            'Excellent': 'green',
            'Low Risk': 'lightgreen',
            'Medium Risk': 'orange',
            'High Risk': 'red'
        }
    )
    st.plotly_chart(fig, use_container_width=True)

# Footer
st.sidebar.markdown("---")
st.sidebar.info(
    "**Phase 1 Features:**\n"
    "✅ Sales Forecasting\n"
    "✅ Customer Segmentation\n"
    "✅ Credit Risk Scoring\n"
    "✅ Smart Dashboard\n\n"
    "**Future Scope (Phase 2):**\n"
    "- Fraud Detection\n"
    "- Cash Flow Prediction\n"
    "- Vendor Analytics\n"
    "- AI Conversational Assistant"
)
