def generate_integers(a, b):
    """
    Given two positive integers a and b, return the even digits between a
    and b, in ascending order.
    """
    low, high = min(a, b), max(a, b)
    return [n for n in range(low, high + 1) if n % 2 == 0 and n < 10]
