from abc import ABC, abstractmethod
from typing import List
from src.domain.model import Candle, Signal

class TradingStrategy(ABC):
    """
    Contrato que debe cumplir cualquier cerebro de trading.
    """
    
    @abstractmethod
    def analyze(self, candles: List[Candle]) -> Signal:
        """
        Recibe la historia del mercado y devuelve una Decisión (Signal).
        """
        pass