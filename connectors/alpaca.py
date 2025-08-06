# connectors/alpaca.py
from connectors.base import BaseConnector
import os
import requests
import pandas as pd
from dotenv import load_dotenv
from utils.logger import get_logger

load_dotenv()

class AlpacaConnector(BaseConnector):
    def __init__(self, symbol='AAPL', timeframe='1Day', limit=100):
        self.symbol = symbol
        self.timeframe = timeframe
        self.limit = limit
        self.logger = get_logger("AlpacaConnector")
        self.base_url = "https://data.alpaca.markets/v2/stocks"
        self.api_key = os.getenv("ALPACA_API_KEY")
        self.secret = os.getenv("ALPACA_API_SECRET")

    def fetch_data(self):
        url = f"{self.base_url}/{self.symbol}/bars"
        params = {
            "timeframe": self.timeframe,
            "limit": self.limit
        }
        headers = {
            "APCA-API-KEY-ID": self.api_key,
            "APCA-API-SECRET-KEY": self.secret
        }
        r = requests.get(url, params=params, headers=headers)
        data = r.json().get('bars', [])
        df = pd.DataFrame(data)
        df["t"] = pd.to_datetime(df["t"])
        df.set_index("t", inplace=True)
        return df[["o", "h", "l", "c", "v"]].rename(columns={
            "o": "open", "h": "high", "l": "low", "c": "close", "v": "volume"
        })

    def place_order(self, symbol, side, qty, price=None):
        self.logger.info(f"[Alpaca SIM ORDER] {side} {qty} of {symbol} at {price or 'market'}")
