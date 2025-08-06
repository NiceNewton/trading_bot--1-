# core/risk_manager.py
class RiskManager:
    def __init__(self, max_position_size=0.3, stop_loss_pct=0.05):
        self.max_position_size = max_position_size
        self.stop_loss_pct = stop_loss_pct
        self.last_buy_price = {}

    def filter_signals(self, signals: list) -> list:
        filtered = []
        for sig in signals:
            if sig["confidence"] < 0.5:
                continue
            filtered.append(sig)
        return filtered

    def should_stop_loss(self, current_price, symbol):
        if symbol not in self.last_buy_price:
            return False
        drop = (self.last_buy_price[symbol] - current_price) / self.last_buy_price[symbol]
        return drop >= self.stop_loss_pct

    def record_buy_price(self, symbol, price):
        self.last_buy_price[symbol] = price
