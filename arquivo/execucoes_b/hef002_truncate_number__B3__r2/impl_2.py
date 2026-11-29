import math


def truncate_number(number: float) -> float:
    """Return the fractional part of a positive float.

    Uses a decomposition via math.modf (fractional and integer parts) rather
    than subtracting floor(number) directly.
    """
    fractional, _integer = math.modf(number)
    return fractional
