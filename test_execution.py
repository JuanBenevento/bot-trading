from src.infrastructure.binance_execution import BinanceExecutionAdapter
from src.domain.model import TradeOrder, Instrument, SignalType

def probar_manos():
    print("--- 👐 Iniciando Artemis Execution Test ---")
    
    # 1. Inicializar (True = Testnet / False = Real)
    # ¡CUIDADO! Si pones False, usará tu dinero real.
    executor = BinanceExecutionAdapter(use_testnet=True) 
    
    # 2. Consultar Saldo
    saldo_usdt = executor.get_balance("USDT")
    print(f"💰 Saldo Disponible: ${saldo_usdt:,.2f} USDT")
    
    if saldo_usdt < 10:
        print("⚠️ Advertencia: Saldo bajo en Testnet. ¿Has creado las claves correctas?")
        return

    # 3. Crear una orden de prueba (Comprar 0.001 BTC)
    # Nota: En Testnet los mínimos pueden variar, pero 0.001 suele funcionar.
    orden_compra = TradeOrder(
        instrument=Instrument("BTC/USDT"),
        quantity=0.001,
        side=SignalType.BUY
    )
    
    # 4. ¡DISPARAR!
    print("\n👇 Intentando comprar 0.001 BTC en Testnet...")
    recibo = executor.execute_order(orden_compra)
    
    if recibo:
        print("\n✨ ¡PRUEBA EXITOSA! Orden enviada correctamente.")
        print(f"📄 Detalles: {recibo}")
    else:
        print("\n❌ La orden falló.")

if __name__ == "__main__":
    probar_manos()