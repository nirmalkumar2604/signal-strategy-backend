def safe_divide(a: float, b: float) -> float:
    """Avoid ZeroDivisionError"""
    if b == 0:
        return 0.0
    return a / b


def round_price(price: float, step: float = 0.05) -> float:
    """Round price to nearest tick"""
    return round(price / step) * step