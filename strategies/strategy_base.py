# strategies/strategy_base.py
from abc import ABC, abstractmethod
import pandas as pd

class StrategyBase(ABC):
    @abstractmethod
    def generate_signals(self, data: pd.DataFrame) -> list:
        """
        Returns a list of signals: [{symbol, action, confidence}]
        """
        pass
