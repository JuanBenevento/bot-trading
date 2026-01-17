import ccxt
import os
from dotenv import load_dotenv
from src.domain.ports import ExecutionPort
from src.domain.model import TradeOrder, SignalType

class BinanceExecutionAdapter(ExecutionPort):
    def __init__(self, use_testnet: bool = True):
        # Cargar variables de entorno (.env)
        load_dotenv()
        
        api_key = os.getenv('BINANCE_API_KEY')
        api_secret = os.getenv('BINANCE_SECRET_KEY')
        
        if not api_key or not api_secret:
            raise ValueError("❌ ERROR: No se encontraron las API KEYS en el archivo .env")

        self.exchange = ccxt.binance({
            'apiKey': api_key,
            'secret': api_secret,
            'enableRateLimit': True,
            'options': {'defaultType': 'spot'}
        })

        if use_testnet:
            self.exchange.set_sandbox_mode(True)
            print("⚠️ EJECUTOR: Modo Testnet (Dinero Ficticio) ACTIVADO")

    def get_balance(self, asset: str) -> float:
        try:
            balance = self.exchange.fetch_balance()
            # 'free' es el dinero disponible para usar
            return float(balance.get(asset, {}).get('free', 0.0))
        except Exception as e:
            print(f"❌ Error obteniendo saldo: {e}")
            return 0.0

    def execute_order(self, order: TradeOrder) -> dict:
        symbol = order.instrument.symbol
        side = 'buy' if order.side == SignalType.BUY else 'sell'
        amount = order.quantity
        
        print(f"🚀 ENVIANDO ORDEN: {side.upper()} {amount} de {symbol}...")
        
        try:
            # Enviar orden de mercado (Market Order) - Se ejecuta YA al mejor precio
            response = self.exchange.create_order(
                symbol=symbol,
                type='market',
                side=side,
                amount=amount
            )
            print(f"✅ ORDEN EJECUTADA: ID {response['id']}")
            return response
            
        except ccxt.InsufficientFunds:
            print("❌ SALDO INSUFICIENTE para operar.")
            return {}
        except Exception as e:
            print(f"❌ ERROR CRÍTICO al ejecutar orden: {e}")
            return {}