# Binance Futures Testnet Trading Bot

A Python-based command-line interface (CLI) trading bot to place orders on the Binance Futures Testnet (USDT-M) using the `python-binance` library.

## Project Overview

This trading bot allows users to interact with their Binance Futures Testnet account from the CLI. It supports placing:
- **MARKET** orders (BUY/SELL)
- **LIMIT** orders (BUY/SELL with specific limit price)
- **STOP_MARKET** orders (BUY/SELL triggered when price crosses a stop-price threshold)

Every execution is fully validated, logged to console, and stored in a local debugging log file.

## Project Structure

```text
trading_bot/
  bot/
    __init__.py          # Exports core module classes
    client.py            # Wraps the Binance Futures Client and credentials
    orders.py            # Encapsulates logic for placing various orders
    validators.py        # Input parameter validations
    logging_config.py    # Log configurations (Console + File)
  logs/                  # Log outputs and simulated log files
    trading_bot.log      # Active run logs
    market_order.log     # Sample log for market order simulation
    limit_order.log      # Sample log for limit order simulation
  cli.py                 # Command Line entrypoint
  .env.example           # Example environment template
  requirements.txt       # Dependencies file
  README.md              # Documentation
```

## Installation & Setup

1. **Clone or copy the directory structure** to your local environment.
2. **Navigate** into the project folder:
   ```bash
   cd trading_bot
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure environment variables**:
   - Create a copy of `.env.example` named `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and fill in your actual Binance Futures Testnet API Key and Secret:
     ```env
     BINANCE_API_KEY=your_testnet_api_key_here
     BINANCE_API_SECRET=your_testnet_api_secret_here
     ```

## Usage Examples

Run the CLI using python from the project root directory.

### 1. Place a MARKET Order
Places a market order to buy 0.01 BTC:
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01
```

### 2. Place a LIMIT Order
Places a limit order to sell 0.01 BTC at $50,000:
```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.01 --price 50000
```

### 3. Place a STOP_MARKET Order
Places a stop market order to buy 0.01 BTC when the market hits $25,000:
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type STOP_MARKET --quantity 0.01 --stop-price 25000
```

## Assumptions

1. **Testnet-Only**: This trading bot is designed explicitly to run on the Binance Futures Testnet (`testnet=True`). It hardcodes the testnet API base endpoint (`https://testnet.binancefuture.com/fapi`) to ensure no real funds are ever placed at risk.
2. **Order Constraints**: The symbol, quantity, price, and stop price must comply with Binance Futures min/max size and price ticks. If invalid, the Binance API will return a `BinanceAPIException`.
3. **Leverage and Margins**: The bot assumes the user's account leverage and margin settings for the target symbol are already configured on the testnet platform. Placing orders does not auto-adjust leverage.
4. **Time in Force (TIF)**: All limit orders default to `GTC` (Good 'Til Canceled) as per requirements.
