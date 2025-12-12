import streamlit as st
import pandas as pd
import requests
import plotly.express as px

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Crypto Tracker Pro",
    page_icon="📈",
    layout="wide"
)

# --- TITLE & STYLE ---
st.title("⚡ Real-Time Crypto Dashboard")
st.markdown("""
<style>
    /* Simple CSS hack to make metrics look pop */
    div[data-testid="metric-container"] {
        background-color: #1e1e1e;
        border: 1px solid #333;
        padding: 10px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# --- API FUNCTION (CACHED) ---
# We use @st.cache_data so we don't spam the API every time you click a button.
# The cache expires every 60 seconds.
@st.cache_data(ttl=60)
def fetch_crypto_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 50,  # Top 50 coins
        "page": 1,
        "sparkline": "true", # Get 7-day trend data
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status() # Raise error if API fails
        return response.json()
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return []

# --- LOAD DATA ---
st.write("Fetching latest market data...")
data = fetch_crypto_data()

# Process data into a clean DataFrame
if data:
    # 1. Extract key fields
    df = pd.DataFrame(data)
    
    # 2. FEATURE: Top 3 Metrics Row
    col1, col2, col3 = st.columns(3)
    
    # Helper to get coin data safely
    def get_coin_metric(symbol):
        coin = df[df['symbol'] == symbol].iloc[0]
        return coin['name'], coin['current_price'], coin['price_change_percentage_24h']

    # Display Top 3 Coins (BTC, ETH, SOL)
    top_coins = ["btc", "eth", "sol"]
    cols = [col1, col2, col3]
    
    for i, symbol in enumerate(top_coins):
        try:
            name, price, change = get_coin_metric(symbol)
            cols[i].metric(
                label=name,
                value=f"${price:,.2f}",
                delta=f"{change:.2f}%"
            )
        except:
            cols[i].warning(f"{symbol.upper()} not found")

    st.markdown("---")

    # 3. INTERACTIVE CHART
    # Let user select a coin to view its 7-day trend
    st.subheader("📊 7-Day Price Trend")
    selected_coin_name = st.selectbox("Select Coin", df['name'].values)
    
    # Get sparkline data for selected coin
    selected_coin = df[df['name'] == selected_coin_name].iloc[0]
    sparkline_data = selected_coin['sparkline_in_7d']['price']
    
    # Plot with Plotly (Interactive)
    fig = px.line(
        y=sparkline_data, 
        x=list(range(len(sparkline_data))),
        labels={'x': 'Hours (Last 7 Days)', 'y': 'Price (USD)'},
        title=f"{selected_coin_name} Price Trend"
    )
    # Style the chart to match dark theme
    fig.update_layout(template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

    # 4. RAW DATA TABLE
    st.subheader("📋 Market Overview (Top 50)")
    # Show specific columns
    display_df = df[['name', 'symbol', 'current_price', 'market_cap', 'total_volume', 'price_change_percentage_24h']]
    # Format the table numbers
    st.dataframe(
        display_df.style.format({
            "current_price": "${:,.2f}",
            "market_cap": "${:,.0f}",
            "total_volume": "${:,.0f}",
            "price_change_percentage_24h": "{:.2f}%"
        }),
        use_container_width=True
    )

    if st.button("Refresh Data"):
        st.cache_data.clear() # Clear cache to force new fetch
        st.rerun()

else:
    st.warning("No data received from API. Please wait a minute and refresh.")