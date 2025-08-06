# strategies/moving_average.py
from strategies.strategy_base import StrategyBase
import pandas as pd

class MovingAverageStrategy(StrategyBase):
    def __init__(self, short_window=20, long_window=50, symbol='BTCUSDT'):
        self.short_window = short_window
        self.long_window = long_window
        self.symbol = symbol

    def generate_signals(self, data: pd.DataFrame) -> list:
        data['short_ma'] = data['close'].rolling(window=self.short_window).mean()
        data['long_ma'] = data['close'].rolling(window=self.long_window).mean()

        signals = []

        if data['short_ma'].iloc[-2] < data['long_ma'].iloc[-2] and data['short_ma'].iloc[-1] > data['long_ma'].iloc[-1]:
            signals.append({"symbol": self.symbol, "action": "BUY", "confidence": 0.8})
        elif data['short_ma'].iloc[-2] > data['long_ma'].iloc[-2] and data['short_ma'].iloc[-1] < data['long_ma'].iloc[-1]:
            signals.append({"symbol": self.symbol, "action": "SELL", "confidence": 0.8})

        return signals
