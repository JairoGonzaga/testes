def multiply(a, b):
    """Return the product of the unit digits of a and b.

    Unit digit is taken as the absolute value modulo 10, so negative
    inputs are handled correctly (e.g. multiply(14, -15) == 4 * 5 == 20).
    """
    return (abs(a) % 10) * (abs(b) % 10)
