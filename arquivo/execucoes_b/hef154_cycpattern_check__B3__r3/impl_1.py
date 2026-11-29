def cycpattern_check(a, b):
    """Return True if b or any rotation of b is a substring of a."""
    if not b:
        return True
    n = len(b)
    for i in range(n):
        rotation = b[i:] + b[:i]
        if rotation in a:
            return True
    return False
