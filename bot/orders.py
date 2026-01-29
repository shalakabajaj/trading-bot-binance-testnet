from .client import BinanceFuturesClient
from .logging_config import setup_logger

logger_market = setup_logger("market_order", "market_order.log")
logger_limit = setup_logger("limit_order", "limit_order.log")


def place_market_order(symbol, side, quantity):
    client = BinanceFuturesClient()

    logger_market.info(
        f"Placing MARKET order: symbol={symbol}, side={side}, qty={quantity}"
    )

    try:
        response = client.place_order(
            symbol=symbol,
            side=side,
            order_type="MARKET",
            quantity=quantity
        )
        logger_market.info(f"MARKET ORDER RESPONSE: {response}")
        return response

    except Exception as e:
        logger_market.error(f"ERROR: {e}")
        raise


def place_limit_order(symbol, side, quantity, price):
    client = BinanceFuturesClient()

    logger_limit.info(
        f"Placing LIMIT order: symbol={symbol}, side={side}, qty={quantity}, price={price}"
    )

    try:
        response = client.place_order(
            symbol=symbol,
            side=side,
            order_type="LIMIT",
            quantity=quantity,
            price=price
        )
        logger_limit.info(f"LIMIT ORDER RESPONSE: {response}")
        return response

    except Exception as e:
        logger_limit.error(f"ERROR: {e}")
        raise
