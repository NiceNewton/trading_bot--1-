# interfaces/streamlit_ui.py
import streamlit as st
import pandas as pd
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from core.metrics import MetricsTracker
from connectors.binance import BinanceConnector
from strategies.moving_average import MovingAverageStrategy
from backtester.backtester import Backtester

st.title("📊 Trading Bot Dashboard")

symbol = st.text_input("Symbol", "BTCUSDT")
short = st.slider("Short MA", 5, 50, 20)
long = st.slider("Long MA", 10, 200, 50)

if st.button("Run Backtest"):
    conn = BinanceConnector(symbol=symbol)
    data = conn.fetch_data()
    strategy = MovingAverageStrategy(short, long, symbol=symbol)
    bt = Backtester(data, strategy)
    portfolio = bt.run()
    
    tracker = MetricsTracker(portfolio)
    st.line_chart(portfolio)
    
    st.markdown(f"**Final Portfolio:** {portfolio[-1]:.2f}")
    st.markdown(f"**Win Rate:** {tracker.win_rate():.2%}")
    st.markdown(f"**Sharpe Ratio:** {tracker.sharpe_ratio():.2f}")
    st.markdown(f"**Profit Factor:** {tracker.profit_factor():.2f}")
