# 📈 Crypto Tracker Pro (Day 3)

A real-time cryptocurrency dashboard built with **Python** and **Streamlit**. It tracks live prices, market caps, and 7-day trends for the top 50 cryptocurrencies using the CoinGecko API.

**Part of the "15 Days, 15 Projects" Challenge.**

## 🚀 Features

* **Live Dashboard:** View real-time prices for Bitcoin, Ethereum, Solana, and more.
* **Interactive Charts:** Zoomable 7-day price trend graphs using **Plotly**.
* **Smart Caching:** Uses `@st.cache_data` to prevent API rate-limiting and improve performance.
* **Offline Mode:** Automatically detects network errors and switches to demo data so the app never crashes.
* **Data Table:** Sortable, filterable view of market metrics.

## 🛠️ Tech Stack

* **Frontend/UI:** [Streamlit](https://streamlit.io/) (Rapid web app development)
* **Data Processing:** [Pandas](https://pandas.pydata.org/) (DataFrames & formatting)
* **Visualization:** [Plotly Express](https://plotly.com/python/) (Interactive line charts)
* **API:** [CoinGecko Public API](https://www.coingecko.com/en/api)

## ⚙️ Installation & Run

### 1. Prerequisites
Ensure you have Python installed.

### 2. Install Dependencies
Open your terminal in the project folder and run:
```bash
pip install streamlit pandas requests plotly
