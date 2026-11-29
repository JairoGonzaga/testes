def sort_array(arr):
    """
    Sort an array by number of ones in binary representation (ascending),
    breaking ties by decimal value (ascending).

    Negative numbers are handled by counting ones in the binary representation
    of their absolute value, as shown by the example
    sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2].
    """
    return sorted(arr, key=lambda x: (bin(abs(x)).count("1"), x))
