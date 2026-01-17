import time
import sys
# 1. AQUÍ AGREGAMOS TradeOrder
from src.domain.model import Instrument, SignalType, TradeOrder 
from src.infrastructure.binance_adapter import BinanceAdapter
from src.infrastructure.binance_execution import BinanceExecutionAdapter
from src.application.strategies.rsi_strategy import RsiStrategy
import src.config as config

def run_artemis():
    print(f"🚀 INICIANDO ARTEMIS V1.0 [{config.SYMBOL}]")
    print("------------------------------------------")

    try:
        data_provider = BinanceAdapter(use_testnet=config.TESTNET_MODE)
        executor = BinanceExecutionAdapter(use_testnet=config.TESTNET_MODE)
        strategy = RsiStrategy(
            period=config.RSI_PERIOD, 
            overbought=config.RSI_OVERBOUGHT, 
            oversold=config.RSI_OVERSOLD
        )
        instrument = Instrument(config.SYMBOL)
    except Exception as e:
        print(f"❌ Error fatal al iniciar componentes: {e}")
        sys.exit(1)

    while True:
        try:
            print("\n⏳ Buscando datos de mercado...")
            
            candles = data_provider.get_recent_candles(
                instrument, 
                timeframe=config.TIMEFRAME, 
                limit=100
            )

            if not candles:
                print("⚠️ No llegaron datos. Reintentando en breve...")
                time.sleep(5)
                continue

            current_price = candles[-1].close
            signal = strategy.analyze(candles)
            
            print(f"   Precio: ${current_price:,.2f} | RSI: {signal.metadata.get('rsi', 0):.2f}")
            print(f"   Diagnóstico: {signal.type.name}")

            # --- CASO: SEÑAL DE COMPRA ---
            if signal.type == SignalType.BUY:
                coin_symbol = config.SYMBOL.split('/')[0] 
                balance_crypto = executor.get_balance(coin_symbol)
                
                if (balance_crypto * current_price) < 5.0: 
                    print("✅ Oportunidad detectada. Ejecutando COMPRA...")
                    # 2. CORREGIDO AQUÍ: Usamos TradeOrder directo
                    order = executor.execute_order(
                        TradeOrder(
                            instrument=instrument,
                            quantity=config.POSITION_SIZE,
                            side=SignalType.BUY
                        )
                    )
                else:
                    print("✋ Señal de COMPRA ignorada: Ya tienes una posición abierta.")

            # --- CASO: SEÑAL DE VENTA ---
            elif signal.type == SignalType.SELL:
                coin_symbol = config.SYMBOL.split('/')[0]
                balance_crypto = executor.get_balance(coin_symbol)
                
                if (balance_crypto * current_price) > 5.0:
                    print("✅ Oportunidad detectada. Ejecutando VENTA...")
                    # 3. CORREGIDO AQUÍ TAMBIÉN
                    order = executor.execute_order(
                        TradeOrder(
                            instrument=instrument,
                            quantity=balance_crypto * 0.99,
                            side=SignalType.SELL
                        )
                    )
                else:
                    print("✋ Señal de VENTA ignorada: No tienes activos para vender.")

            print(f"💤 Durmiendo {config.CHECK_INTERVAL_SECONDS} segundos...")
            time.sleep(config.CHECK_INTERVAL_SECONDS)

        except KeyboardInterrupt:
            print("\n🛑 Deteniendo Artemis manualmente...")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Error en el bucle principal: {e}")
            time.sleep(5)

if __name__ == "__main__":
    run_artemis()