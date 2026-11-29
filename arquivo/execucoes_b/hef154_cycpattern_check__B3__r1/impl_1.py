def cycpattern_check(a, b):
    """Return True if b or any of its rotations is a substring of a."""
    if len(b) == 0:
        return True
    rotations = [b[i:] + b[:i] for i in range(len(b))]
    return any(rot in a for rot in rotations)
