import re

_SYMBOL_PATTERN = re.compile(r"^[A-Za-z0-9]{5,12}$")


def validate_symbol(symbol: str) -> str:
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol is required and must be a string.")

    symbol = symbol.strip().upper()
    if not _SYMBOL_PATTERN.match(symbol):
        raise ValueError("Symbol must contain only letters and numbers, e.g. BTCUSDT.")

    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must be a USDT futures pair, e.g. BTCUSDT.")

    return symbol


def validate_side(side: str) -> str:
    if not side or not isinstance(side, str):
        raise ValueError("Side is required.")

    normalized = side.strip().upper()
    if normalized not in {"BUY", "SELL"}:
        raise ValueError("Side must be BUY or SELL.")

    return normalized


def validate_order_type(order_type: str) -> str:
    if not order_type or not isinstance(order_type, str):
        raise ValueError("Order type is required.")

    normalized = order_type.strip().upper()
    if normalized not in {"MARKET", "LIMIT"}:
        raise ValueError("Order type must be MARKET or LIMIT.")

    return normalized


def validate_quantity(quantity: str) -> float:
    if quantity is None:
        raise ValueError("Quantity is required.")

    try:
        value = float(str(quantity).strip())
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a numeric value.")

    if value <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return value


def validate_price(price: str) -> float:
    if price is None:
        raise ValueError("Price is required for LIMIT orders.")

    try:
        value = float(str(price).strip())
    except (TypeError, ValueError):
        raise ValueError("Price must be a numeric value.")

    if value <= 0:
        raise ValueError("Price must be greater than zero.")

    return value


def validate_leverage(level: str) -> int:
    if level is None:
        raise ValueError("Leverage is required.")

    try:
        leverage = int(str(level).strip())
    except (TypeError, ValueError):
        raise ValueError("Leverage must be an integer value.")

    if not 1 <= leverage <= 125:
        raise ValueError("Leverage must be between 1 and 125.")

    return leverage
