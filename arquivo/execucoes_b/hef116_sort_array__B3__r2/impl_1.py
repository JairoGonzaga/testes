def sort_array(arr):
    """
    Sort an array by number of ones in binary representation (ascending),
    breaking ties by decimal value (ascending).
    """
    return sorted(arr, key=lambda x: (bin(x).count("1"), x))
