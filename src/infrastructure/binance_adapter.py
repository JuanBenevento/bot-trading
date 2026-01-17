import ccxt
from datetime import datetime
from typing import List
from src.domain.model import Instrument, Candle
from src.domain.ports import MarketDataProvider

class BinanceAdapter(MarketDataProvider):
    def __init__(self, use_testnet: bool = False):
        """
        Inicializa la conexión con Binance.
        Si use_testnet=True, usa la red de pruebas (sandbox).
        """
        self.exchange = ccxt.binance({
            'enableRateLimit': True, # Evita que nos baneen por muchas peticiones
            'options': {
                'defaultType': 'spot' # Operamos en mercado Spot (contado)
            }
        })
        
        if use_testnet:
            self.exchange.set_sandbox_mode(True)
            print("⚠️ ADVERTENCIA: Usando Binance Testnet")

    def get_recent_candles(self, instrument: Instrument, timeframe: str = '1h', limit: int = 100) -> List[Candle]:
        """
        Descarga velas históricas y las convierte a objetos Candle del Dominio.
        """
        symbol = instrument.symbol
        
        try:
            # 1. Llamada a la API de Binance (Infraestructura pura)
            # Devuelve una lista de listas: [[timestamp, open, high, low, close, vol], ...]
            ohlcv_data = self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
            
            candles = []
            
            # 2. Mapping (Transformación de Datos Crudos a Dominio)
            for row in ohlcv_data:
                ts, o, h, l, c, v = row
                
                # Convertir timestamp (ms) a datetime
                dt_object = datetime.fromtimestamp(ts / 1000.0)
                
                # Crear la entidad Candle
                candle = Candle(
                    instrument=instrument,
                    timestamp=dt_object,
                    open=float(o),
                    high=float(h),
                    low=float(l),
                    close=float(c),
                    volume=float(v)
                )
                candles.append(candle)
                
            return candles

        except ccxt.NetworkError as e:
            print(f"❌ Error de red conectando a Binance: {e}")
            return []
        except ccxt.ExchangeError as e:
            print(f"❌ Error del Exchange: {e}")
            return []

    def get_current_price(self, instrument: Instrument) -> float:
        """
        Obtiene el último precio operado.
        """
        try:
            ticker = self.exchange.fetch_ticker(instrument.symbol)
            return float(ticker['last'])
        except Exception as e:
            print(f"❌ Error obteniendo precio: {e}")
            return 0.0