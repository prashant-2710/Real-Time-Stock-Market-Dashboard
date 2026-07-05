import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px

# 1. Page Title and Styling
st.set_page_config(page_title="Stock Market Dashboard", layout="wide")
st.title("📈 Real-Time Stock Market Dashboard")
st.write("Track live stock prices and visualize historical trends instantly.")

# 2. Sidebar Configuration for User Inputs
st.sidebar.header("Dashboard Configuration")
ticker = st.sidebar.text_input("Enter Stock Ticker Symbol (e.g., AAPL, GOOG, MSFT)", value="AAPL").upper()

# Date picker inputs
start_date = st.sidebar.date_input("Start Date", value=pd.to_datetime("2025-01-01"))
end_date = st.sidebar.date_input("End Date", value=pd.to_datetime("today"))

# Moving Average configurations
ma_window = st.sidebar.slider("Moving Average Window (Days)", min_value=5, max_value=50, value=20)

# 3. Data Ingestion & Processing
if ticker:
    st.subheader(f"Displaying data for: {ticker}")
    
    # Fetching live stock data using yfinance API
    with st.spinner("Fetching live stock data..."):
        stock_data = yf.download(ticker, start=start_date, end=end_date)
    
    if stock_data.empty:
        st.error("Invalid ticker or no data found for the selected date range. Please try again.")
    else:
        # Data manipulation: Calculate the Moving Average using Pandas
        stock_data['Moving Average'] = stock_data['Close'].rolling(window=ma_window).mean()
        
        # 4. KPI Cards (Show the latest metrics)
        latest_price = float(stock_data['Close'].iloc[-1])
        prev_price = float(stock_data['Close'].iloc[-2])
        price_change = latest_price - prev_price
        
        col1, col2 = st.columns(2)
        col1.metric(label="Latest Closing Price", value=f"${latest_price:.2f}", delta=f"${price_change:.2f}")
        col2.metric(label="Total Trading Volume", value=f"{int(stock_data['Volume'].iloc[-1]):,}")
        
        # 5. Interactive Visualization using Plotly
        st.write("### Stock Price Trend & Technical Indicator")
        fig = px.line(stock_data, x=stock_data.index, y=['Close', 'Moving Average'],
                      labels={'value': 'Price ($)', 'Date': 'Timeline'},
                      title=f"{ticker} Share Price vs {ma_window}-Day Moving Average")
        st.plotly_chart(fig, use_container_width=True)
        
        # 6. Raw Data Display
        with st.expander("📂 View Raw Historical Data"):
            st.dataframe(stock_data.tail(10))