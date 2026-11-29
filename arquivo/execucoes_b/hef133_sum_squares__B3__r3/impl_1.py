import math


def sum_squares(lst):
    """Return the sum of squares of each element after rounding it up (ceiling)."""
    return sum(math.ceil(x) ** 2 for x in lst)
