import argparse
import sys

from bot.logging_config import setup_logging
from bot.validators import validate_order
from bot.client import BinanceClient, BinanceAPIError, NetworkError
from bot.orders import place_market_order, place_limit_order, place_stop_limit_order

def main():
    setup_logging()
    
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP_LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop-price", type=float)
    
    args = parser.parse_args()
    
    try:
        symbol = validate_order(
            args.symbol, args.side, args.type, 
            args.quantity, args.price, args.stop_price
        )
        
        client = BinanceClient()
        
        if args.type == "MARKET":
            place_market_order(client, symbol, args.side, args.quantity)
        elif args.type == "LIMIT":
            place_limit_order(client, symbol, args.side, args.quantity, args.price)
        elif args.type == "STOP_LIMIT":
            place_stop_limit_order(client, symbol, args.side, args.quantity, args.price, args.stop_price)
            
        print("✅ done")
        
    except ValueError as e:
        print(f"❌ failed: {e}")
        sys.exit(1)
    except (BinanceAPIError, NetworkError) as e:
        # api errors already logged in the client, just print here
        print(f"❌ failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ failed: something broke unexpectedly ({e})")
        sys.exit(1)

if __name__ == "__main__":
    main()
