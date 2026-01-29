import argparse

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

from bot.orders import (
    place_market_order,
    place_limit_order
)


def main():
    parser = argparse.ArgumentParser(
        description="Simplified Binance Futures Trading Bot (Testnet)"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Price (for LIMIT orders only)")

    args = parser.parse_args()

    # VALIDATION
    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.quantity)

    price = None
    if order_type == "LIMIT":
        if not args.price:
            raise ValueError("Price is required for LIMIT orders")
        price = validate_price(args.price)

    print("\n===== ORDER REQUEST SUMMARY =====")
    print(f"Symbol     : {symbol}")
    print(f"Side       : {side}")
    print(f"Type       : {order_type}")
    print(f"Quantity   : {quantity}")
    if price:
        print(f"Price      : {price}")
    print("=================================\n")

    # Execute order
    if order_type == "MARKET":
        response = place_market_order(symbol, side, quantity)
    else:
        response = place_limit_order(symbol, side, quantity, price)

    # Print response to user
    print("\n===== ORDER RESPONSE =====")
    print(response)
    print("==========================\n")


if __name__ == "__main__":
    main()
