from bot.client import BinanceClient
from bot.logging_config import setup_logger, log_request, log_response, log_error, log_order_placed

logger = setup_logger()

ENDPOINT = "/fapi/v1/order"


def format_order_response(response: dict) -> dict:
    """Extract and return the key fields from a Binance order response."""
    return {
        "order_id": response.get("orderId"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "type": response.get("type"),
        "status": response.get("status"),
        "quantity": response.get("origQty"),
        "executed_qty": response.get("executedQty"),
        "avg_price": response.get("avgPrice"),
        "price": response.get("price"),
        "stop_price": response.get("stopPrice"),
        "time_in_force": response.get("timeInForce"),
    }


def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    """Place a MARKET order on Binance Futures Testnet."""
    client = BinanceClient()

    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
    }

    log_request(logger, ENDPOINT, params)

    try:
        response = client.post(ENDPOINT, params)
        log_response(logger, ENDPOINT, response)
        log_order_placed(logger, "MARKET", symbol, side)
        return format_order_response(response)

    except Exception as e:
        log_error(logger, f"place_market_order | {symbol} {side}", e)
        raise


def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict:
    """Place a LIMIT order on Binance Futures Testnet."""
    client = BinanceClient()

    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": "GTC",
    }

    log_request(logger, ENDPOINT, params)

    try:
        response = client.post(ENDPOINT, params)
        log_response(logger, ENDPOINT, response)
        log_order_placed(logger, "LIMIT", symbol, side)
        return format_order_response(response)

    except Exception as e:
        log_error(logger, f"place_limit_order | {symbol} {side} @ {price}", e)
        raise