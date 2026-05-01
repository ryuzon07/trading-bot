import logging

log = logging.getLogger(__name__)

def _clean_order(resp: dict) -> dict:
    """strips out the 20 extra fields binance sends back that we don't care about"""
    return {
        "orderId": resp.get("orderId"),
        "status": resp.get("status"),
        "executedQty": resp.get("executedQty"),
        "avgPrice": resp.get("avgPrice", "0.0"),
        "type": resp.get("type"),
        "side": resp.get("side")
    }

def place_market_order(client, symbol: str, side: str, quantity: float) -> dict:
    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": str(quantity)
    }
    
    print(f"\n[pre-order] MARKET {side} {quantity} {symbol}")
    
    resp = client.place_order(**params)
    clean = _clean_order(resp)
    
    print(f"[response] {clean}\n")
    return clean

def place_limit_order(client, symbol: str, side: str, quantity: float, price: float) -> dict:
    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": str(quantity),
        "price": str(price),
        "timeInForce": "GTC" # good till cancel
    }
    
    print(f"\n[pre-order] LIMIT {side} {quantity} {symbol} @ {price}")
    
    resp = client.place_order(**params)
    clean = _clean_order(resp)
    
    print(f"[response] {clean}\n")
    return clean

def place_stop_limit_order(client, symbol: str, side: str, quantity: float, price: float, stop_price: float) -> dict:
    # binance futures uses 'STOP' for stop limit
    params = {
        "symbol": symbol,
        "side": side,
        "type": "STOP",
        "quantity": str(quantity),
        "price": str(price),
        "stopPrice": str(stop_price),
        "timeInForce": "GTC"
    }
    
    print(f"\n[pre-order] STOP_LIMIT {side} {quantity} {symbol} @ {price} (stop {stop_price})")
    
    resp = client.place_order(**params)
    clean = _clean_order(resp)
    
    print(f"[response] {clean}\n")
    return clean
