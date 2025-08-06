# core/strategy_engine.py
from connectors.base import BaseConnector
from strategies import StrategyBase
from core.order_manager import OrderManager
from core.risk_manager import RiskManager
from utils.logger import get_logger

class StrategyEngine:
    def __init__(self, connector: BaseConnector, strategy: StrategyBase, mode='paper'):
        self.connector = connector
        self.strategy = strategy
        self.mode = mode
        self.order_manager = OrderManager(connector, mode)
        self.risk_manager = RiskManager()
        self.logger = get_logger("StrategyEngine")

    def run(self):
        try:
            data = self.connector.fetch_data()
            signals = self.strategy.generate_signals(data)
            filtered_signals = self.risk_manager.filter_signals(signals)
            self.order_manager.execute_signals(filtered_signals)
        except Exception as e:
            self.logger.exception(f"Error running strategy: {e}")
