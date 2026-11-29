# Worked examples by hand (unit digit = abs(n) % 10, sign ignored):
# multiply(148, 412): units 8 and 2 -> 8 * 2 = 16
# multiply(19, 28):   units 9 and 8 -> 9 * 8 = 72
# multiply(14, -15):  units 4 and 5 (abs of -15 -> 5) -> 4 * 5 = 20
# multiply(2020, 1851): units 0 and 1 -> 0 * 1 = 0

def multiply(a, b):
    """Return the product of the unit digits of two integers."""
    return (abs(a) % 10) * (abs(b) % 10)
