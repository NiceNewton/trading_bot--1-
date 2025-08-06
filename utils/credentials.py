# utils/credentials.py

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

def get_binance_credentials():
    return {
        "api_key": os.getenv("BINANCE_API_KEY"),
        "api_secret": os.getenv("BINANCE_API_SECRET")
    }

def get_alpaca_credentials():
    return {
        "api_key": os.getenv("ALPACA_API_KEY"),
        "api_secret": os.getenv("ALPACA_API_SECRET")
    }

def get_telegram_token():
    return os.getenv("TELEGRAM_BOT_TOKEN")

def get_telegram_admin_id():
    return int(os.getenv("TELEGRAM_ADMIN_ID", "0"))
