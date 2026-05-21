def validate_inputs(symbol, side, order_type, quantity, price=None, stop_price=None):
    """
    Validates the input parameters for a trading order.
    Raises ValueError with a clear message on validation failure.
    """
    # 1. Validate symbol
    if not isinstance(symbol, str) or not symbol:
        raise ValueError("Symbol must be a non-empty string.")
    if symbol != symbol.upper():
        raise ValueError(f"Symbol '{symbol}' must be uppercase (e.g., BTCUSDT).")

    # 2. Validate side
    if side not in ("BUY", "SELL"):
        raise ValueError(f"Side must be 'BUY' or 'SELL', got '{side}'.")

    # 3. Validate order type
    valid_order_types = ("MARKET", "LIMIT", "STOP_MARKET")
    if order_type not in valid_order_types:
        raise ValueError(f"Order type must be one of {valid_order_types}, got '{order_type}'.")

    # 4. Validate quantity
    try:
        qty_float = float(quantity)
    except (TypeError, ValueError):
        raise ValueError(f"Quantity must be a valid number, got '{quantity}'.")
    
    if qty_float <= 0:
        raise ValueError(f"Quantity must be a positive float, got {qty_float}.")

    # 5. Validate price for LIMIT orders
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        try:
            price_float = float(price)
        except (TypeError, ValueError):
            raise ValueError(f"Price must be a valid number, got '{price}'.")
        if price_float <= 0:
            raise ValueError(f"Price must be a positive float, got {price_float}.")

    # 6. Validate stop price for STOP_MARKET orders
    if order_type == "STOP_MARKET":
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_MARKET orders.")
        try:
            stop_price_float = float(stop_price)
        except (TypeError, ValueError):
            raise ValueError(f"Stop price must be a valid number, got '{stop_price}'.")
        if stop_price_float <= 0:
            raise ValueError(f"Stop price must be a positive float, got {stop_price_float}.")
            
    return True
