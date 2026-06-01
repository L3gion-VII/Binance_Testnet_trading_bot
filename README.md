# Binance Futures Testnet Trading Bot

A structured Python trading bot for Binance Futures Testnet (USDT-M). Places Market and Limit orders via authenticated REST API calls, validates all input before hitting the API, logs every request and response to file, and guides users through a Rich-powered interactive CLI.

---

## Project Structure
```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py           # Binance REST API client
│   ├── orders.py           # Order placement logic
│   ├── validators.py       # Input validation
│   └── logging_config.py   # Logging setup
├── logs/
│   └── trading_bot.log     # Auto-generated on first run
├── cli.py                  # CLI entry point
├── .env                    # Your API keys (never commit this)
├── .env.example            # Template for API keys
├── requirements.txt
└── README.md
```
---

## Setup

### 1. Get Binance Futures Testnet API Keys

- Go to https://testnet.binancefuture.com
- Register and log in
- Go to Account > API Management > Create API
- Copy your API Key and Secret

### 2. Clone or download the project

    cd trading_bot

### 3. Create and activate a virtual environment

    python -m venv venv
    venv\Scripts\activate        # Windows
    source venv/bin/activate     # Mac/Linux

### 4. Install dependencies

    pip install requests==2.31.0 typer==0.9.0 click==8.1.7 python-dotenv==1.0.1 rich==13.7.1

### 5. Add your API keys

Open .env and fill in your keys:

    BINANCE_API_KEY=your_api_key_here
    BINANCE_API_SECRET=your_api_secret_here

---

## How to Run

### Check configuration

    python cli.py info

### Place an order

    python cli.py place

The bot will prompt you step by step for all required fields.
After each order, you will be asked whether to place another or exit.

---

## Run Examples

### Market Order

    Symbol:     BTCUSDT
    Side:       BUY
    Order Type: MARKET
    Quantity:   0.001

### Limit Order

    Symbol:     BTCUSDT
    Side:       SELL
    Order Type: LIMIT
    Quantity:   0.001
    Price:      99000

---

## Logging

All API requests, responses, and errors are logged to logs/trading_bot.log.

Example log entries:

    2024-01-15 10:23:45 | INFO     | REQUEST  | /fapi/v1/order | params={...}
    2024-01-15 10:23:46 | INFO     | RESPONSE | /fapi/v1/order | data={...}
    2024-01-15 10:23:46 | INFO     | ORDER    | MARKET BUY BTCUSDT placed successfully

---

## Assumptions

- All orders are placed on Binance Futures Testnet (USDT-M). No real funds are used.
- LIMIT orders use timeInForce=GTC (Good Till Cancelled) by default.
- Quantity precision depends on the symbol — use appropriate decimal places (e.g. 0.001 for BTCUSDT).
- API keys must be set in .env before running. The app will not start without them.
- STOP/STOP_MARKET order types are not supported on Binance Futures Testnet and have been excluded. Only MARKET and LIMIT orders are supported.
- Testnet accounts have a limited fake USDT balance. If you get a "Margin is insufficient" 
  error, log in to testnet.binancefuture.com, go to Asset/Wallet, and claim free testnet 
  USDT before retrying.

---

## Requirements

- Python 3.x
- Binance Futures Testnet account and API credentials
