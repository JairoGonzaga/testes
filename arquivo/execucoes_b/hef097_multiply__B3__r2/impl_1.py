def multiply(a, b):
    """Return the product of the unit digits of a and b.

    Unit digit is taken as the absolute value's last digit, so negative
    inputs are handled (e.g. multiply(14, -15) == 4 * 5 == 20).
    """
    unit_a = abs(a) % 10
    unit_b = abs(b) % 10
    return unit_a * unit_b
