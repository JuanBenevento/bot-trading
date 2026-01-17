from typing import List
from ta.momentum import RSIIndicator
from src.domain.model import Candle, Signal, SignalType, Instrument
from src.domain.strategy_port import TradingStrategy
from src.application.utils import candles_to_dataframe
from datetime import datetime

class RsiStrategy(TradingStrategy):
    def __init__(self, period: int = 14, overbought: int = 70, oversold: int = 30):
        self.period = period
        self.overbought = overbought
        self.oversold = oversold

    def analyze(self, candles: List[Candle]) -> Signal:
        if not candles or len(candles) < self.period:
            return self._crear_senal_neutral(candles[-1].instrument if candles else None)

        df = candles_to_dataframe(candles)
        
        rsi_indicator = RSIIndicator(close=df['close'], window=self.period)
        df['rsi'] = rsi_indicator.rsi()
        
        last_rsi = df['rsi'].iloc[-1]
        last_timestamp = df.index[-1]
        instrument = candles[-1].instrument

        print(f"📊 Análisis {instrument.symbol}: RSI actual = {last_rsi:.2f}")

        signal_type = SignalType.NEUTRAL
        strength = 0.0

        if last_rsi < self.oversold:
            signal_type = SignalType.BUY
            strength = (self.oversold - last_rsi) / self.oversold 

        elif last_rsi > self.overbought:
            signal_type = SignalType.SELL
            strength = (last_rsi - self.overbought) / (100 - self.overbought)

        return Signal(
            instrument=instrument,
            type=signal_type,
            strength=strength,
            timestamp=last_timestamp,
            metadata={"rsi": last_rsi}
        )

    def _crear_senal_neutral(self, instrument):
        return Signal(
            instrument=instrument or Instrument("UNKNOWN"),
            type=SignalType.NEUTRAL,
            strength=0.0,
            timestamp=datetime.now()
        )