def move_one_ball(arr):
    """Return True if some number of right shifts sorts arr in non-decreasing order.

    An empty array is considered sorted (returns True).
    """
    n = len(arr)
    if n == 0:
        return True

    # Find the index of the minimum element; a sorted rotation starts there.
    min_index = arr.index(min(arr))

    # Rotate so the minimum is first, then check the result is sorted.
    rotated = arr[min_index:] + arr[:min_index]
    return all(rotated[i] <= rotated[i + 1] for i in range(n - 1))
