import pandas as pd
from typing import List
from src.domain.model import Candle

def candles_to_dataframe(candles: List[Candle]) -> pd.DataFrame:
    """
    Convierte una lista de objetos Candle (Dominio) a un pandas DataFrame (Análisis).
    """
    if not candles:
        return pd.DataFrame()

    data = [
        {
            "timestamp": c.timestamp,
            "open": c.open,
            "high": c.high,
            "low": c.low,
            "close": c.close,
            "volume": c.volume
        }
        for c in candles
    ]
    
    df = pd.DataFrame(data)
    df.set_index("timestamp", inplace=True) # Usamos la fecha como índice
    return df
  