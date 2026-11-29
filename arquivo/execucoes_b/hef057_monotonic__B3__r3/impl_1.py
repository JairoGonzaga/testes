def monotonic(l: list):
    """Return True is list elements are monotonically increasing or decreasing."""
    increasing = all(a <= b for a, b in zip(l, l[1:]))
    decreasing = all(a >= b for a, b in zip(l, l[1:]))
    return increasing or decreasing
