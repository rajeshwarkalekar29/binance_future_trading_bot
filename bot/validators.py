import re
from typing import Optional

class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass

def validate_symbol(symbol: str) -> str:
    """
    Validates Binance symbol format (e.g., BTCUSDT).
    Must be uppercase and alphanumeric.
    """
    if not symbol:
        raise ValidationError("Symbol cannot be empty.")
    
    # Binance symbols are usually 3-5 chars for base + 3-5 chars for quote
    if not re.match(r'^[A-Z0-9]{3,20}$', symbol.upper()):
        raise ValidationError(f"Invalid symbol format: {symbol}")
    
    return symbol.upper()

def validate_side(side: str) -> str:
    """
    Validates trade side (BUY/SELL).
    """
    side_upper = side.upper()
    if side_upper not in ['BUY', 'SELL']:
        raise ValidationError(f"Invalid side: {side}. Must be BUY or SELL.")
    return side_upper

def validate_order_type(order_type: str) -> str:
    """
    Validates order type (MARKET/LIMIT/STOP_MARKET).
    """
    type_upper = order_type.upper()
    valid_types = ['MARKET', 'LIMIT', 'STOP_MARKET']
    if type_upper not in valid_types:
        raise ValidationError(f"Invalid order type: {order_type}. Must be one of {valid_types}.")
    return type_upper

def validate_quantity(quantity: str) -> float:
    """
    Validates that quantity is a positive number.
    """
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValidationError(f"Quantity must be greater than 0. Got: {qty}")
        return qty
    except ValueError:
        raise ValidationError(f"Invalid quantity: {quantity}. Must be a number.")

def validate_price(price: Optional[str], required: bool = False) -> Optional[float]:
    """
    Validates that price is a positive number.
    """
    if not price:
        if required:
            raise ValidationError("Price is required for this order type.")
        return None
    
    try:
        p = float(price)
        if p <= 0:
            raise ValidationError(f"Price must be greater than 0. Got: {p}")
        return p
    except ValueError:
        raise ValidationError(f"Invalid price: {price}. Must be a number.")

def validate_stop_price(stop_price: Optional[str], required: bool = False) -> Optional[float]:
    """
    Validates that stop price is a positive number.
    """
    if not stop_price:
        if required:
            raise ValidationError("Stop price is required for STOP_LIMIT orders.")
        return None
    
    try:
        sp = float(stop_price)
        if sp <= 0:
            raise ValidationError(f"Stop price must be greater than 0. Got: {sp}")
        return sp
    except ValueError:
        raise ValidationError(f"Invalid stop price: {stop_price}. Must be a number.")
