from abc import ABC, abstractmethod
from typing import List
from src.domain.model import Instrument, Candle, TradeOrder

class MarketDataProvider(ABC):
    """
    Puerto de Salida (Out-Port):
    Define cómo el sistema pide datos históricos al mundo exterior.
    """

    @abstractmethod
    def get_recent_candles(self, instrument: Instrument, timeframe: str, limit: int = 100) -> List[Candle]:
        """
        Debe retornar una lista de velas ordenadas por fecha.
        """
        pass

    @abstractmethod
    def get_current_price(self, instrument: Instrument) -> float:
        """
        Debe retornar el precio actual en tiempo real.
        """
        pass
      
class ExecutionPort(ABC):
    """
    Puerto de Salida (Out-Port):
    Define cómo el sistema envía órdenes al mercado.
    """

    @abstractmethod
    def execute_order(self, order: 'TradeOrder') -> dict:
        """
        Envía una orden y retorna el recibo del exchange (ID de orden, precio ejecutado, etc).
        """
        pass
    
    @abstractmethod
    def get_balance(self, asset: str) -> float:
        """
        Consulta el saldo disponible de una moneda (ej: 'USDT').
        """
        pass