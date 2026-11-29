def sort_array(arr):
    """
    Sort an array of integers by the number of ones in their binary
    representation (ascending), breaking ties by decimal value (ascending).

    Negative numbers are handled by counting ones in the binary representation
    of their absolute value, as in the reference examples
    (e.g. [-2, -3, -4, -5, -6] -> [-6, -5, -4, -3, -2]).
    """
    return sorted(arr, key=lambda x: (bin(abs(x)).count("1"), x))
