import streamlit as st
from datetime import date
import yfinance as yf
from prophet import Prophet
from prophet.plot import plot_plotly
from plotly import graph_objs as go
import pandas as pd
import numpy as np # Import numpy for ravel

# -----------------------------
# App Title
# -----------------------------
st.title('📈 Stock Prediction Analysis')

# -----------------------------
# Date Range
# -----------------------------
START = "2023-08-08"
TODAY = date.today().strftime("%Y-%m-%d")

# -----------------------------
# Stock Selection
# -----------------------------
stocks = ('TATASTEEL.NS', 'TTML.NS', 'ADANIGREEN.NS', 'RVNL.NS', 'IRFC.NS')
selected_stock = st.selectbox('Choose Stock for prediction', stocks)

# -----------------------------
# Load Data with caching
# -----------------------------
@st.cache_data
def load_data(ticker):
    try:
        # Using auto_adjust=True for cleaner price data
        data = yf.download(ticker, start=START, end=TODAY, auto_adjust=True) 
        if data.empty:
            return None
        data.reset_index(inplace=True)
        return data
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return None

data_load_state = st.text('Loading data...')
data = load_data(selected_stock)

if data is None or data.empty:
    st.error("No data available for this stock. Please choose another stock or try again later.")
    st.stop()

data_load_state.text('Loading data... done!')

st.subheader(f'Data for {selected_stock}')
st.write(data.tail())

# -----------------------------
# Plot Raw Data
# -----------------------------
def plot_raw_data():
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=data['Date'], y=data['Open'], mode='lines', name="Stock Open"))
    fig.add_trace(go.Scatter(x=data['Date'], y=data['Close'], mode='lines', name="Stock Close"))
    fig.update_layout(title_text='Time Series Data with Rangeslider', xaxis_rangeslider_visible=True)
    st.plotly_chart(fig)

plot_raw_data()

# ==============================================================================
# 🚀 CORE FIX: Force 1-Dimensional Array using .values.ravel()
# ==============================================================================

# 1. Check if 'Close' and 'Date' columns exist
if 'Close' not in data.columns or 'Date' not in data.columns:
    st.error("Error: Required 'Date' or 'Close' column is missing from the stock data.")
    st.stop()

# 2. Create the new DataFrame structure from scratch
# Use .values.ravel() on both Series to guarantee a flat 1D array, 
# resolving the "shape (N, 1)" ValueError.
df_train = pd.DataFrame({
    'ds': data['Date'].values.ravel(), 
    'y': data['Close'].values.ravel()
})

# 3. Apply pd.to_numeric on the 'y' column (now guaranteed to be 1D)
df_train['y'] = pd.to_numeric(df_train['y'], errors='coerce')

# 4. Drop any rows where the conversion failed
df_train = df_train.dropna(subset=['y'])

# 5. Final check for Prophet
if df_train.empty:
    st.error("Data conversion failed: 'Close' column became all invalid numeric values after processing.")
    st.stop()
    
# ==============================================================================
# End of Fix
# ==============================================================================

# -----------------------------
# Prophet Forecasting
# -----------------------------
# Instantiate and fit the model
m = Prophet()
m.fit(df_train)

n_years = st.slider('Years of prediction:', 1, 4)
period = n_years * 365
future = m.make_future_dataframe(periods=period)
forecast = m.predict(future)

# -----------------------------
# Display Forecast Data
# -----------------------------
st.subheader('Forecast Data')
st.write(forecast.tail())

st.write(f'Forecast plot for {n_years} years')
fig1 = plot_plotly(m, forecast)
st.plotly_chart(fig1)

st.write("Forecast Components")
fig2 = m.plot_components(forecast)
st.pyplot(fig2)