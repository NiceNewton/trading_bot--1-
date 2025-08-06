# core/metrics.py
import numpy as np

class MetricsTracker:
    def __init__(self, portfolio_values: list):
        self.returns = np.diff(portfolio_values) / portfolio_values[:-1]

    def sharpe_ratio(self, risk_free_rate=0.01, periods_per_year=252):
        if len(self.returns) < 2:
            return 0
        excess_returns = self.returns - (risk_free_rate / periods_per_year)
        return np.mean(excess_returns) / (np.std(excess_returns) + 1e-8) * np.sqrt(periods_per_year)

    def win_rate(self):
        wins = np.sum(self.returns > 0)
        return wins / len(self.returns) if len(self.returns) else 0

    def profit_factor(self):
        gains = np.sum(self.returns[self.returns > 0])
        losses = -np.sum(self.returns[self.returns < 0])
        return gains / losses if losses > 0 else np.inf
