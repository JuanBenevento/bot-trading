from dataclasses import dataclass
from datetime import datetime
from enum import Enum, auto
from typing import Optional

# --- VALUE OBJECTS ---
# En DDD, un Value Object se define por sus atributos, no por identidad.
# Si dos instrumentos son "BTC/USDT", son el mismo.

@dataclass(frozen=True)
class Instrument:
    symbol: str # Ej: "BTC/USDT"

    def __str__(self):
        return self.symbol

class SignalType(Enum):
    BUY = auto()
    SELL = auto()
    NEUTRAL = auto()

# --- ENTITIES ---
# Objetos principales que fluyen por tu sistema

@dataclass(frozen=True)
class Candle:
    """
    Representa una vela japonesa (OHLCV).
    Es la unidad mínima de información que el bot necesita para decidir.
    """
    instrument: Instrument
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float

    @property
    def is_bullish(self) -> bool:
        """Helper: Retorna True si el precio subió en esta vela"""
        return self.close > self.open

@dataclass
class Signal:
    """
    El resultado de pensar. La Estrategia emite esto.
    """
    instrument: Instrument
    type: SignalType
    strength: float # 0.0 a 1.0 (Qué tan seguro está el bot)
    timestamp: datetime
    metadata: Optional[dict] = None # Para guardar info extra (ej: "RSI estaba en 30")

@dataclass
class TradeOrder:
    """
    La intención de ejecutar una operación en el Exchange.
    """
    instrument: Instrument
    quantity: float
    side: SignalType # BUY o SELL
    price: Optional[float] = None # None significa "A precio de mercado"
    
    def get_value_usdt(self) -> float:
        """Calcula el valor aproximado en dólares"""
        if self.price:
            return self.quantity * self.price
        return 0.0