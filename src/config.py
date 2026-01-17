# --- PARÁMETROS DEL BOT ---

# Activo a operar
SYMBOL = "BTC/USDT"
TIMEFRAME = "1m"  # 1 minuto para pruebas rápidas (en producción usa 1h o 4h)

# Estrategia RSI
RSI_PERIOD = 14
RSI_OVERBOUGHT = 70
RSI_OVERSOLD = 30

# Gestión de Capital (Risk Management)
# Cuánto comprar en cada operación (en la moneda base, ej: BTC)
# OJO: En Binance el mínimo suele ser unos 10-15 USDT. 
# Si BTC vale 95k, 0.0002 BTC son unos 19 USD.
POSITION_SIZE = 0.0002 

# Configuración Técnica
TESTNET_MODE = True  # ¡Siempre True para pruebas!
CHECK_INTERVAL_SECONDS = 10  # Esperar 10 seg entre chequeos