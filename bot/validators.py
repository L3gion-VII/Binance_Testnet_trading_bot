VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


def validate_symbol(symbol: str) -> str:
    """Validate trading pair symbol."""
    symbol = symbol.strip().upper()
    if not symbol:
        raise ValueError("Symbol cannot be empty. Example: BTCUSDT")
    if not symbol.isalpha():
        raise ValueError(f"Invalid symbol '{symbol}'. Use only letters. Example: BTCUSDT")
    if len(symbol) < 5:
        raise ValueError(f"Symbol '{symbol}' is too short. Example: BTCUSDT")
    return symbol


def validate_side(side: str) -> str:
    """Validate order side — must be BUY or SELL."""
    side = side.strip().upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be one of: {', '.join(VALID_SIDES)}")
    return side


def validate_order_type(order_type: str) -> str:
    """Validate order type — MARKET, LIMIT"""
    order_type = order_type.strip().upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Must be one of: {', '.join(VALID_ORDER_TYPES)}")
    return order_type


def validate_quantity(quantity: str) -> float:
    """Validate quantity — must be a positive number."""
    try:
        qty = float(quantity)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid quantity '{quantity}'. Must be a number. Example: 0.01")
    if qty <= 0:
        raise ValueError(f"Quantity must be greater than zero. Got: {qty}")
    return qty


def validate_price(price: str) -> float:
    """Validate price — must be a positive number."""
    try:
        p = float(price)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid price '{price}'. Must be a number. Example: 95000")
    if p <= 0:
        raise ValueError(f"Price must be greater than zero. Got: {p}")
    return p

def validate_order_input(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: str = None,
) -> dict:
    """
    Run all validations and return a clean dict of validated values.
    Price is required for LIMIT orders.
    """
    validated = {
        "symbol": validate_symbol(symbol),
        "side": validate_side(side),
        "order_type": validate_order_type(order_type),
        "quantity": validate_quantity(quantity),
    }

    if validated["order_type"] == "LIMIT":
        if not price:
            raise ValueError("Price is required for LIMIT orders.")
        validated["price"] = validate_price(price)

    return validated