from src.domain.model import Instrument
from src.infrastructure.binance_adapter import BinanceAdapter

def probar_conexion():
    print("--- Iniciando Prueba de Conexión ---")
    
    # 1. Instanciar el adaptador (infraestructura)
    adapter = BinanceAdapter(use_testnet=False) # Usamos False para ver datos reales de mercado
    
    # 2. Definir qué queremos ver (Dominio)
    btc = Instrument(symbol="BTC/USDT")
    
    # 3. Pedir el precio actual
    precio = adapter.get_current_price(btc)
    print(f"🔵 Precio Actual de BTC: ${precio:,.2f} USDT")
    
    # 4. Pedir las últimas 5 velas de 1 hora
    print("\n--- Descargando últimas 5 velas (1h) ---")
    velas = adapter.get_recent_candles(btc, timeframe='1h', limit=5)
    
    for v in velas:
        print(f"🕒 {v.timestamp} | Cierre: {v.close} | Vol: {v.volume}")

    if precio > 0 and len(velas) > 0:
        print("\n✅ ÉXITO TOTAL: El sistema recibe datos de Binance correctamente.")
    else:
        print("\n❌ FALLO: Algo salió mal.")

if __name__ == "__main__":
    probar_conexion()