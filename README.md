# Binance Futures Testnet Trading Bot

A production-grade, modular Python application for placing orders on the Binance Futures Testnet (USDT-M). This bot supports Market, Limit, and Stop-Limit orders with robust validation, logging, and error handling.

## Features

- **Order Types**: Support for `MARKET`, `LIMIT`, and `STOP_LIMIT` orders.
- **Structured Architecture**: Clear separation between CLI, order logic, validation, and API client layers.
- **Robust Validation**: Comprehensive input validation for symbols, quantities, prices, and sides.
- **Logging**: Detailed logging of all requests, responses, and errors to `trading_bot.log`.
- **Error Handling**: Graceful handling of API errors, network issues, and invalid inputs.

## Project Structure

```text
trading_bot/
  bot/
    __init__.py
    client.py          # Binance API client wrapper
    orders.py          # Order placement and business logic
    validators.py      # Input validation logic
    logging_config.py  # Centralized logging configuration
  cli.py               # Command-line interface entry point
  README.md            # Project documentation
  requirements.txt     # Python dependencies
  trading_bot.log      # Application logs (generated at runtime)
```

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher.
- A Binance Futures Testnet account. [Register here](https://testnet.binancefuture.com/).

### 2. Install Dependencies
Clone the repository and install the required packages:
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
The bot requires your Binance Testnet API credentials. Set them as environment variables:

**Linux/macOS:**
```bash
export BINANCE_API_KEY='your_testnet_api_key'
export BINANCE_API_SECRET='your_testnet_api_secret'
```

**Windows (Command Prompt):**
```cmd
set BINANCE_API_KEY=your_testnet_api_key
set BINANCE_API_SECRET=your_testnet_api_secret
```

## Usage Examples

### Place a Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### Place a Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 65000
```

### Place a Stop-Limit Order (Bonus Feature)
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.002 --stop_price 70000
```

## Assumptions

1. **Testnet Only**: The bot is hardcoded to use the Binance Futures Testnet base URL (`https://testnet.binancefuture.com`) to prevent accidental real-fund usage.
2. **USDT-M Futures**: The implementation focuses on USDⓈ-Margined futures contracts.
3. **Time in Force**: All Limit and Stop-Limit orders default to `GTC` (Good Till Cancelled).
4. **Symbol Formatting**: The bot automatically converts symbols to uppercase.

## Logging

Logs are saved to `trading_bot.log` in the following format:
`timestamp | level | module | message`

Example log entries:
```text
2026-02-21 06:50:20,186 | INFO | trading_bot.orders | Preparing to place MARKET BUY order for BTCUSDT with quantity 0.001.
2026-02-21 06:50:20,186 | INFO | trading_bot.client | Sending order request: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
```
