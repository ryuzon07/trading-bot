def validate_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    if not symbol:
        raise ValueError("symbol is required")
        
    symbol = symbol.strip().upper()
    
    if side not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
        
    if order_type not in ("MARKET", "LIMIT", "STOP_LIMIT"):
        raise ValueError("type must be MARKET, LIMIT, or STOP_LIMIT")
        
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("quantity must be greater than 0")
    except (ValueError, TypeError):
        raise ValueError("quantity must be a number")
        
    if order_type in ("LIMIT", "STOP_LIMIT"):
        if not price:
            raise ValueError("price is required for limit orders")
        try:
            p = float(price)
            if p <= 0:
                raise ValueError("price must be greater than 0")
        except (ValueError, TypeError):
            raise ValueError("price must be a number")
            
    if order_type == "STOP_LIMIT":
        if not stop_price:
            raise ValueError("stop_price is required for stop limit orders")
        try:
            sp = float(stop_price)
            if sp <= 0:
                raise ValueError("stop_price must be greater than 0")
        except (ValueError, TypeError):
            raise ValueError("stop_price must be a number")

    return symbol
