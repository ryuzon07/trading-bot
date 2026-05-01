# Binance Futures Testnet Trading Bot

A Python CLI script to place orders on the Binance Futures Testnet. It handles request signing, basic validation, and logs what it does. 

## Setup

Make sure you're on Python 3.8+ so you don't run into weird syntax issues.

1. Clone or download this repo.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## .env config

You need testnet API keys. Copy `.env.example` to `.env` and fill them in:

```bash
cp .env.example .env
```

## Running it

Use the CLI to place orders. Here are some examples:

**Market Buy**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```
Output:
```
[pre-order] MARKET BUY 0.01 BTCUSDT
[response] {'orderId': 1234567, 'status': 'NEW', 'executedQty': '0.0000', 'avgPrice': '0.00', 'type': 'MARKET', 'side': 'BUY'}

✅ done
```

**Market Sell**
```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 1.5
```

**Limit Buy**
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 60000
```

**Stop-Limit Sell**
```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.01 --price 59000 --stop-price 59500
```

## Log files

Everything runs through the standard library logging module. Console gets INFO and above. Check `logs/trading_bot.log` for the full DEBUG traces if you need to see exactly what went to Binance.

## Assumptions

- We are only hitting `https://testnet.binancefuture.com`
- Binance uses `STOP` for stop-limit orders on futures, which is slightly annoying but handled in the code
- You want GTC (Good Till Cancel) for limit orders

## Structure

```
trading_bot/
  bot/
    __init__.py
    client.py
    orders.py
    validators.py
    logging_config.py
  cli.py
```
