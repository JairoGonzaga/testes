def move_one_ball(arr):
    """Return True if some number of right shifts sorts arr in non-decreasing order.

    An empty array returns True. Elements are guaranteed to be unique.
    """
    n = len(arr)
    if n == 0:
        return True

    # Count how many times the sequence "descends" when read cyclically.
    # A rotation of a sorted array has at most one such descent (including
    # the wrap-around from the last element to the first).
    descents = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            descents += 1

    return descents <= 1
