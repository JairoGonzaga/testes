def truncate_number(number: float) -> float:
    """Return the decimal part of a positive floating point number.

    The decimal part is the leftover after removing the integer part
    (the largest integer smaller than or equal to the number), so the
    result is always in the range [0, 1).
    """
    return number - int(number)
