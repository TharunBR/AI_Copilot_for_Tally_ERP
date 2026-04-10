import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from data.data_loader import DataLoader
from data.data_generator import generate_sample_sales_data, generate_sample_customer_data, generate_sample_payment_data
from models.sales_forecaster import SalesForecaster
from models.customer_segmentation import CustomerSegmentation
from models.credit_risk_scorer import CreditRiskScorer
from auth_ui import init_session_state, show_login_page, show_user_info, apply_premium_styles

# Page config (must be first Streamlit command)
st.set_page_config(
    page_title="TallyAI - Premium Analytics",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
init_session_state()

# Check authentication
if not st.session_state.authenticated:
    show_login_page()
    st.stop()

# Apply premium styling for authenticated users
apply_premium_styles()

# Additional premium dark theme styles
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Premium dark theme */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        background-size: 400% 400%;
        animation: gradientShift 20s ease infinite;
        font-family: 'Inter', sans-serif;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Glassmorphic cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .metric-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 48px rgba(102, 126, 234, 0.4);
        border-color: rgba(102, 126, 234, 0.5);
        box-shadow: 0 8px 12px rgba(255,255,255,0.2);
    }
    
    /* Header styling */
    h1 {
        color: #FFFFFF;
        font-weight: 700;
    }
    
    h2, h3, p, span, div {
        color: #FFFFFF !important;
    }
    
    .stMarkdown {
        color: #FFFFFF;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 20px;
        background-color: #1a1a1a;
        color: #FFFFFF;
        border: 1px solid #333333;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Plotly charts */
    .js-plotly-plot {
        border-radius: 15px;
        overflow: hidden;
    }
    
    /* Radio buttons (Navigation) */
    .stRadio > div {
        background-color: #1a1a1a;
        padding: 1rem;
        border-radius: 10px;
        border: 1px solid #333333;
    }
    
    .stRadio > div > label {
        color: #FFFFFF !important;
        padding: 0.5rem;
        border-radius: 5px;
        transition: all 0.3s ease;
    }
    
    .stRadio > div > label:hover {
        background-color: #333333;
    }
    
    .stRadio > div > label > div {
        color: #FFFFFF !important;
    }
    
    /* Selected radio button */
    .stRadio > div > label[data-baseweb="radio"] > div:first-child {
        background-color: #FFFFFF;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #CCCCCC !important;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #1a1a1a !important;
        color: #FFFFFF !important;
        border: 1px solid #333333;
    }
    
    /* Dataframe */
    .stDataFrame {
        background-color: #1a1a1a;
        color: #FFFFFF;
    }
    
    /* Info/Success/Warning boxes */
    .stAlert {
        background-color: #1a1a1a !important;
        color: #FFFFFF !important;
        border: 1px solid #333333;
    }
    </style>
""", unsafe_allow_html=True)

# Show user info in sidebar
show_user_info()

# Title with user greeting
user_name = st.session_state.user.get('full_name', st.session_state.user['username'])
st.title(f"🚀 Welcome back, {user_name.split()[0]}!")
st.markdown("*Your AI-Powered Business Intelligence Platform*")

# Sidebar Navigation
st.sidebar.markdown("---")
st.sidebar.header("📊 Navigation")
page = st.sidebar.radio("Select Module", [
    "📈 Sales Forecasting",
    "👥 Customer Segmentation",
    "⚠️ Credit Risk Scoring",
    "📊 Smart Dashboard"
], label_visibility="collapsed")

# Data source selection
st.sidebar.markdown("---")
st.sidebar.header("💾 Data Source")
data_loader = DataLoader()
available_files = data_loader.get_available_files()

use_sample_data = st.sidebar.checkbox("Use Sample Data", value=len(available_files) == 0)

if not use_sample_data and len(available_files) > 0:
    st.sidebar.subheader("Select Your Datasets")
    
    sales_files = [f for f in available_files if any(x in f.lower() for x in ['sales', 'revenue'])]
    if not sales_files:
        sales_files = available_files
    sales_file = st.sidebar.selectbox("Sales Data", sales_files, key='sales')
    
    customer_files = [f for f in available_files if any(x in f.lower() for x in ['customer', 'client'])]
    if not customer_files:
        customer_files = available_files
    customer_file = st.sidebar.selectbox("Customer Data", customer_files, key='customer')
    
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

if data_source == "actual":
    st.sidebar.success("✅ Using your datasets")
else:
    st.sidebar.info("ℹ️ Using sample data")

# Sales Forecasting Page
if page == "📈 Sales Forecasting":
    st.header("📈 Sales Forecasting")
    st.markdown("Predict future sales using advanced time-series analysis")
    
    forecast_period = st.radio(
        "Select Forecast Period:",
        options=["3 Months", "6 Months", "12 Months"],
        horizontal=True
    )
    
    period_mapping = {"3 Months": 90, "6 Months": 180, "12 Months": 365}
    forecast_days = period_mapping[forecast_period]
    
    with st.spinner("🔮 Training forecasting model..."):
        forecaster = SalesForecaster()
        forecaster.train(sales_data)
        forecast = forecaster.forecast(periods=forecast_days)
    
    forecast_future = forecast.tail(forecast_days)
    
    st.subheader("📊 Historical Sales Data")
    fig_historical = go.Figure()
    
    fig_historical.add_trace(go.Scatter(
        x=sales_data['date'],
        y=sales_data['sales'],
        mode='lines+markers',
        name='Historical Sales',
        line=dict(color='#667eea', width=3),
        marker=dict(size=5),
        fill='tozeroy',
        fillcolor='rgba(102, 126, 234, 0.1)'
    ))
    
    fig_historical.update_layout(
        title=f"Historical Sales Trend ({len(sales_data)} data points)",
        xaxis_title="Date",
        yaxis_title="Sales (₹)",
        hovermode='x unified',
        height=450,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Arial, sans-serif", size=12),
        xaxis=dict(
            rangeselector=dict(
                buttons=list([
                    dict(count=1, label="1M", step="month", stepmode="backward"),
                    dict(count=3, label="3M", step="month", stepmode="backward"),
                    dict(count=6, label="6M", step="month", stepmode="backward"),
                    dict(count=1, label="1Y", step="year", stepmode="backward"),
                    dict(step="all", label="All")
                ]),
                bgcolor="#333333",
                activecolor="#667eea",
                font=dict(color="#FFFFFF"),
                bordercolor="#666666",
                borderwidth=1
            ),
            rangeslider=dict(visible=False),
            type="date"
        )
    )
    
    st.plotly_chart(fig_historical, use_container_width=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("💰 Total Sales", f"₹{sales_data['sales'].sum():,.0f}")
    with col2:
        st.metric("📊 Average Sales", f"₹{sales_data['sales'].mean():,.0f}")
    with col3:
        st.metric("📈 Peak Sales", f"₹{sales_data['sales'].max():,.0f}")
    with col4:
        st.metric("📉 Lowest Sales", f"₹{sales_data['sales'].min():,.0f}")
    
    st.markdown("---")
    
    st.subheader(f"🔮 Sales Forecast - Next {forecast_period}")
    fig_forecast = go.Figure()
    
    fig_forecast.add_trace(go.Scatter(
        x=forecast_future['ds'],
        y=forecast_future['yhat'],
        mode='lines+markers',
        name='Forecasted Sales',
        line=dict(color='#764ba2', width=3),
        marker=dict(size=6)
    ))
    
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
        fillcolor='rgba(118, 75, 162, 0.2)',
        hoverinfo='skip'
    ))
    
    fig_forecast.update_layout(
        title=f"Forecasted Sales for Next {forecast_period}",
        xaxis_title="Date",
        yaxis_title="Forecasted Sales (₹)",
        hovermode='x unified',
        height=450,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Arial, sans-serif", size=12)
    )
    
    st.plotly_chart(fig_forecast, use_container_width=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(f"💵 Total Forecast", f"₹{forecast_future['yhat'].sum():,.0f}")
    with col2:
        st.metric("📊 Avg Forecast", f"₹{forecast_future['yhat'].mean():,.0f}")
    with col3:
        # Compare forecast to recent historical data (last 90 days) for more accurate growth
        recent_days = min(90, len(sales_data))
        recent_avg = sales_data['sales'].tail(recent_days).mean()
        growth = ((forecast_future['yhat'].mean() / recent_avg) - 1) * 100
        st.metric("📈 Growth vs Recent", f"{growth:+.1f}%", 
                 help=f"Compared to last {recent_days} days average")
    with col4:
        st.metric("🎯 Peak Forecast", f"₹{forecast_future['yhat'].max():,.0f}")

# Customer Segmentation Page
elif page == "👥 Customer Segmentation":
    st.header("👥 Customer Segmentation & Loyalty Insights")
    st.markdown("AI-powered customer grouping with actionable recommendations")
    
    segmenter = CustomerSegmentation(n_clusters=4)
    segmented_data = segmenter.segment(customer_data)
    segmented_data = segmenter.recommend_discounts(segmented_data)
    segmented_data = segmenter.generate_ai_insights(segmented_data)
    
    # Clean data for visualization - ensure no NaN values in plot parameters
    segmented_data.loc[:, 'avg_purchase_value'] = segmented_data['avg_purchase_value'].fillna(0).replace([np.inf, -np.inf], 0)
    segmented_data.loc[:, 'total_purchases'] = segmented_data['total_purchases'].fillna(0).replace([np.inf, -np.inf], 0)
    segmented_data.loc[:, 'total_amount'] = segmented_data['total_amount'].fillna(0).replace([np.inf, -np.inf], 0)
    
    col1, col2 = st.columns(2)
    
    with col1:
        segment_counts = segmented_data['segment_label'].value_counts()
        fig = px.pie(
            values=segment_counts.values,
            names=segment_counts.index,
            title="Customer Segment Distribution",
            hole=0.4,
            color_discrete_sequence=px.colors.sequential.Purples_r
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(
            segmented_data,
            x='total_purchases',
            y='total_amount',
            color='segment_label',
            size='avg_purchase_value',
            hover_data=['customer_id'],
            title="Customer Segments (Purchase Behavior)",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("🎯 Segment Insights")
    for segment in segmented_data['segment_label'].unique():
        with st.expander(f"📌 {segment}", expanded=False):
            segment_df = segmented_data[segmented_data['segment_label'] == segment]
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("👥 Customers", len(segment_df))
            with col2:
                st.metric("🛒 Avg Purchases", f"{segment_df['total_purchases'].mean():.0f}")
            with col3:
                st.metric("💰 Avg Revenue", f"₹{segment_df['total_amount'].mean():,.0f}")
            with col4:
                st.metric("🎁 Discount", segment_df['recommended_discount'].iloc[0])
            
            st.markdown(f"**📋 Strategy:** {segment_df['strategy'].iloc[0]}")
            st.info(f"🤖 **AI Insight:** {segment_df['ai_insight'].iloc[0]}")
            
            # Vendor/Customer List Table
            st.markdown("---")
            st.markdown(f"**📋 Vendor List ({len(segment_df)} vendors)**")
            
            # Prepare display table
            display_df = segment_df[['customer_id', 'total_purchases', 'total_amount', 
                                     'avg_purchase_value', 'days_since_last_purchase']].copy()
            display_df.columns = ['Vendor ID', 'Total Purchases', 'Total Amount (₹)', 
                                  'Avg Purchase (₹)', 'Days Since Last Purchase']
            
            # Format currency columns
            display_df['Total Amount (₹)'] = display_df['Total Amount (₹)'].apply(lambda x: f"₹{x:,.0f}")
            display_df['Avg Purchase (₹)'] = display_df['Avg Purchase (₹)'].apply(lambda x: f"₹{x:,.0f}")
            
            # Sort by total amount descending
            display_df = display_df.sort_values('Total Purchases', ascending=False)
            
            st.dataframe(display_df, use_container_width=True, hide_index=True)

# Credit Risk Scoring Page
elif page == "⚠️ Credit Risk Scoring":
    st.header("⚠️ Dynamic Customer Credit Risk Scoring")
    st.markdown("Evaluate customer payment behavior and reliability")
    
    scorer = CreditRiskScorer()
    risk_data = scorer.calculate_risk_score(payment_data)
    risk_data = scorer.recommend_credit_terms(risk_data)
    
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
                'Excellent': '#A3BE8C',
                'Low Risk': '#88C0D0',
                'Medium Risk': '#EBCB8B',
                'High Risk': '#BF616A'
            }
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.histogram(
            risk_data,
            x='risk_score',
            nbins=20,
            title="Risk Score Distribution",
            labels={'risk_score': 'Risk Score', 'count': 'Customers'},
            color_discrete_sequence=['#667eea']
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("⚠️ High Risk Customers")
    high_risk = risk_data[risk_data['risk_category'] == 'High Risk'].sort_values('risk_score')
    
    if len(high_risk) > 0:
        st.dataframe(
            high_risk[['customer_id', 'risk_score', 'outstanding_amount', 
                      'recommended_credit_days', 'monitoring_frequency']].head(10),
            use_container_width=True
        )
    else:
        st.success("✅ No high-risk customers found!")

# Smart Dashboard Page
elif page == "📊 Smart Dashboard":
    st.header("📊 Smart Business Dashboard")
    st.markdown("Real-time overview of all AI insights")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("💰 Total Sales", f"₹{sales_data['sales'].sum():,.0f}")
    with col2:
        st.metric("👥 Total Customers", len(customer_data))
    with col3:
        st.metric("📊 Avg Purchase", f"₹{customer_data['avg_purchase_value'].mean():,.0f}")
    with col4:
        scorer = CreditRiskScorer()
        risk_data = scorer.calculate_risk_score(payment_data)
        high_risk_pct = (len(risk_data[risk_data['risk_category'] == 'High Risk']) / len(risk_data)) * 100
        st.metric("⚠️ High Risk %", f"{high_risk_pct:.1f}%")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.line(
            sales_data.tail(90),
            x='date',
            y='sales',
            title="Sales Trend (Last 90 Days)"
        )
        fig.update_traces(line_color='#667eea', line_width=3)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        segmenter = CustomerSegmentation(n_clusters=4)
        segmented_data = segmenter.segment(customer_data)
        segment_counts = segmented_data['segment_label'].value_counts()
        
        fig = px.pie(
            values=segment_counts.values,
            names=segment_counts.index,
            title="Customer Segments",
            hole=0.4
        )
        st.plotly_chart(fig, use_container_width=True)

# Footer
st.sidebar.markdown("---")
st.sidebar.info(
    "**✨ Premium Features:**\n"
    "✅ Secure Authentication\n"
    "✅ Sales Forecasting\n"
    "✅ Customer Segmentation\n"
    "✅ Credit Risk Scoring\n"
    "✅ Smart Dashboard"
)
