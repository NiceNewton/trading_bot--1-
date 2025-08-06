# connectors/base.py
from abc import ABC, abstractmethod

class BaseConnector(ABC):
    @abstractmethod
    def authenticate(self): pass

    @abstractmethod
    def fetch_data(self): pass

    @abstractmethod
    def place_order(self, symbol, side, qty, price=None): pass
