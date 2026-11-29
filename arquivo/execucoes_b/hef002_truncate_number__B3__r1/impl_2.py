import math


def truncate_number(number: float) -> float:
    """Return the fractional part of a positive float.

    Uses the decomposition number = integer_part + fractional_part, where the
    integer part is obtained via math.modf-free arithmetic: the fractional part
    is computed as number - floor(number), which is the leftover part in [0, 1).
    """
    return float(number) - math.floor(number)
