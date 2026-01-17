from src.domain.model import Instrument
from src.infrastructure.binance_adapter import BinanceAdapter
from src.application.strategies.rsi_strategy import RsiStrategy

def probar_cerebro():
    print("--- 🧠 Iniciando Artemis Brain Test ---")
    
    # 1. Infraestructura
    adapter = BinanceAdapter()
    btc = Instrument("BTC/USDT")
    
    # 2. Descargar suficientes datos (necesitamos > 14 velas para el RSI)
    print("📥 Descargando datos de mercado...")
    velas = adapter.get_recent_candles(btc, timeframe='1h', limit=50)
    
    # 3. Instanciar Estrategia
    # Vamos a ser agresivos para probar: Compra si RSI < 40, Vende si > 60
    estrategia = RsiStrategy(period=14, oversold=40, overbought=60)
    
    # 4. Ejecutar análisis
    signal = estrategia.analyze(velas)
    
    print("\nRESULTADO DEL ANÁLISIS:")
    print(f"📅 Fecha: {signal.timestamp}")
    print(f"📈 Indicador RSI: {signal.metadata['rsi']:.2f}")
    print(f"🚦 DECISIÓN DEL BOT: {signal.type.name}")
    print(f"💪 Fuerza de convicción: {signal.strength:.2%}")

    if signal.type.name == "BUY":
        print("\n🚀 ¡El bot quiere COMPRAR!")
    elif signal.type.name == "SELL":
        print("\n🔻 ¡El bot quiere VENDER!")
    else:
        print("\n😴 El bot dice que esperes.")

if __name__ == "__main__":
    probar_cerebro()