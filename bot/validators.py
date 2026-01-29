def validate_symbol(symbol: str):
    if not symbol or not symbol.isalnum():
        raise ValueError("Invalid symbol format. Example: BTCUSDT")
    return symbol.upper()


def validate_side(side: str):
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type: str):
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type


def validate_quantity(qty: str):
    try:
        qty = float(qty)
        if qty <= 0:
            raise ValueError()
        return qty
    except:
        raise ValueError("Quantity must be a positive number")


def validate_price(price: str):
    try:
        price = float(price)
        if price <= 0:
            raise ValueError()
        return price
    except:
        raise ValueError("Price must be a positive number for LIMIT orders")
