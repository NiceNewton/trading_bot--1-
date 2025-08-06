# backtester/backtester.py
import pandas as pd
from strategies.moving_average import MovingAverageStrategy
from utils.logger import get_logger
from core.metrics import MetricsTracker

logger = get_logger("Backtester")

class Backtester:
    def __init__(self, data: pd.DataFrame, strategy, initial_capital=10000):
        self.data = data.copy()
        self.strategy = strategy
        self.initial_capital = initial_capital
        self.position = 0
        self.cash = initial_capital
        self.portfolio = []
    
    def run(self):
        for i in range(60, len(self.data)):
            subset = self.data.iloc[:i]
            signals = self.strategy.generate_signals(subset)
            close_price = self.data['close'].iloc[i]
            for signal in signals:
                if signal["action"] == "BUY" and self.position == 0:
                    self.position = self.cash / close_price
                    self.cash = 0
                    logger.info(f"BUY at {close_price}")
                elif signal["action"] == "SELL" and self.position > 0:
                    self.cash = self.position * close_price
                    self.position = 0
                    logger.info(f"SELL at {close_price}")
            portfolio_value = self.cash + self.position * close_price
            self.portfolio.append(portfolio_value)
        tracker = MetricsTracker(self.portfolio)
        print(f"📊 Final Portfolio: {self.portfolio[-1]:.2f}")
        print(f"✅ Win Rate: {tracker.win_rate():.2%}")
        print(f"📈 Sharpe Ratio: {tracker.sharpe_ratio():.2f}")
        print(f"💰 Profit Factor: {tracker.profit_factor():.2f}")

        
        return self.portfolio
   
