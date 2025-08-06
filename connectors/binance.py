# connectors/binance.py
from connectors.base import BaseConnector
import pandas as pd
import requests
import time
import os
from utils.logger import get_logger
from dotenv import load_dotenv

load_dotenv()

class BinanceConnector(BaseConnector):
    def __init__(self, symbol='BTCUSDT', interval='1h', limit=100):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.base_url = "https://api.binance.com"
        self.symbol = symbol
        self.interval = interval
        self.limit = limit
        self.logger = get_logger("BinanceConnector")

    def authenticate(self):
        # Public data fetch only for now; expand for order placement
        pass

    def fetch_data(self) -> pd.DataFrame:
        endpoint = f"/api/v3/klines"
        url = f"{self.base_url}{endpoint}"
        params = {
            "symbol": self.symbol,
            "interval": self.interval,
            "limit": self.limit
        }
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            raw = response.json()
            df = pd.DataFrame(raw, columns=[
                "timestamp", "open", "high", "low", "close", "volume",
                "_", "_", "_", "_", "_", "_"
            ])
            df["timestamp"] = pd.to_datetime(df["timestamp"], unit='ms')
            df.set_index("timestamp", inplace=True)
            df = df.astype(float)
            return df[["open", "high", "low", "close", "volume"]]
        except Exception as e:
            self.logger.error(f"Failed to fetch data: {e}")
            return pd.DataFrame()

    def place_order(self, symbol, side, qty, price=None):
        self.logger.info(f"[SIMULATED ORDER] {side} {qty} of {symbol} at {price or 'market'}")
