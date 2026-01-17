# 🏹 Artemis | Motor de Trading con Arquitectura Hexagonal

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Architecture](https://img.shields.io/badge/Architecture-Hexagonal-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-MVP-yellow.svg)

**Artemis** es un bot de trading algorítmico desarrollado en Python, diseñado bajo los principios de **Arquitectura Hexagonal (Ports & Adapters)** y **Domain-Driven Design (DDD)**. 

Su objetivo es desacoplar la lógica financiera (Estrategias) de los proveedores de datos (Binance, CCXT), permitiendo un sistema robusto, testable y fácilmente escalable.

---

## 🏗️ Arquitectura del Proyecto

El sistema sigue estrictamente la separación de responsabilidades:

```text
src/
├── domain/           # 🧠 EL NÚCLEO (Puro Python, sin librerías externas)
│   ├── model.py      # Entidades (Candle, Instrument, Order)
│   ├── ports.py      # Interfaces (Contratos para Data y Ejecución)
│   └── strategy_port.py # Interfaz para estrategias intercambiables
│
├── application/      # ⚙️ CASOS DE USO (Orquestación)
│   └── strategies/   # Implementaciones de lógica (RSI, MACD, etc.)
│
└── infrastructure/   # 🔌 ADAPTADORES (Mundo Real)
    ├── binance_adapter.py    # Conexión con CCXT (Lectura)
    └── binance_execution.py  # Ejecución de órdenes (Escritura)
✨ Características Principales
Arquitectura Limpia: El Dominio no conoce a la Infraestructura. Se puede cambiar Binance por otro exchange sin tocar la lógica de negocio.

Gestión de Dependencias: Utiliza Poetry para un entorno determinista y aislado.

Estrategia Modular: Implementación actual basada en RSI (Mean Reversion) con gestión de estado (State Machine).

Protección de Capital: Lógica defensiva para evitar sobre-operar o comprar sin saldo.

Modo Híbrido: Soporte nativo para operar en Testnet (simulado) o Mainnet (real) mediante configuración.

🚀 Tecnologías
Lenguaje: Python 3.11

Gestión de Paquetes: Poetry

Conexión Exchange: CCXT

Análisis Técnico: Pandas & Ta-Lib

Configuración: Python-dotenv & Pydantic

🛠️ Instalación y Uso
Clonar el repositorio:

Bash

git clone [https://github.com/JuanBenevento/artemis-trading.git](https://github.com/JuanBenevento/artemis-trading.git)
cd artemis-trading
Instalar dependencias con Poetry:

Bash

poetry install
Configurar variables de entorno: Crea un archivo .env en la raíz y agrega tus credenciales (usa Testnet para pruebas):

Ini, TOML

BINANCE_API_KEY=tu_api_key
BINANCE_SECRET_KEY=tu_secret_key
Ejecutar el bot:

Bash

poetry run python main.py
⚙️ Configuración (src/config.py)
Puedes ajustar los parámetros de la estrategia directamente en el archivo de configuración:

SYMBOL: Par de trading (ej: "BTC/USDT")

TIMEFRAME: Temporalidad de las velas (ej: "1h")

RSI_PERIOD: Periodo del indicador (Default: 14)

⚠️ Disclaimer
Este software es para fines educativos y de demostración de ingeniería de software. El trading de criptomonedas conlleva un alto riesgo. El autor no se hace responsable de pérdidas financieras derivadas del uso de este código.

Autor: Juan Manuel Benevento