🧠 Modular Trading Bot (Crypto & Stocks)
A production-ready Python trading bot that supports multiple strategies, exchanges, and execution modes — with Docker support, Telegram interface, and metrics tracking.

🚀 Features
✅ Multi-market support (Binance, Alpaca)
✅ Modular plug-in strategy system (e.g., Moving Average, RSI, MACD)
✅ Backtesting, Paper Trading, Live Trading
✅ Telegram command interface
✅ Streamlit dashboard (optional)
✅ Scheduler for auto-trading
✅ Risk manager + Metrics (Sharpe ratio, win rate, profit factor)
✅ Docker + GitHub Actions (CI/CD ready)

📁 Project Structure
bash
Copy
Edit
trading_bot/
├── main.py                # Entry point
├── config/
│   └── config.yaml        # Bot settings
├── connectors/            # Exchange connectors (Binance, Alpaca)
├── core/                  # Strategy engine, order manager, risk logic
├── strategies/            # Plug-and-play strategy modules
├── backtester/            # Backtesting engine
├── interfaces/            # Telegram, Streamlit
├── utils/                 # Logging, config, scheduler
├── Dockerfile             # Docker deployment
├── requirements.txt
├── .env.example           # Template for API keys
└── .github/workflows/     # GitHub Actions CI/CD
⚙️ Installation
bash
Copy
Edit
git clone https://github.com/nicenewton/trading-bot.git
cd trading-bot
pip install -r requirements.txt
cp .env.example .env
🔐 Environment Setup
.env.example

env
Copy
Edit
# Binance
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret

# Alpaca
ALPACA_API_KEY=your_key
ALPACA_API_SECRET=your_secret

# Telegram
TELEGRAM_BOT_TOKEN=your_token
TELEGRAM_ADMIN_ID=your_telegram_id
⚡ Usage
bash
Copy
Edit
# Run a paper trading session
python main.py --mode paper --strategy moving_average

# Run a backtest
python main.py --mode backtest --strategy moving_average

# Start auto-scheduler
python main.py --mode loop

# Launch Telegram control bot
python -m interfaces.telegram_bot
📊 Streamlit Dashboard
bash
Copy
Edit
streamlit run interfaces/streamlit_ui.py
🐳 Docker Deployment
bash
Copy
Edit
docker build -t trading-bot .
docker run --env-file .env trading-bot
🧪 GitHub Actions CI/CD
Automatic linting and Docker build on every push to master. Configured in:

bash
Copy
Edit
.github/workflows/ci.yml
🛡️ License
MIT License

Copyright (c) 2025 NICE NEWTON

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:
