def cycpattern_check(a, b):
    """Return True if b or any of its rotations is a substring of a."""
    if not b:
        return True
    n = len(b)
    rotations = [b[i:] + b[:i] for i in range(n)]
    return any(rot in a for rot in rotations)
