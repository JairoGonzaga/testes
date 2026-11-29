def sort_even(l: list):
    even_values = sorted(l[::2])
    result = list(l)
    result[::2] = even_values
    return result
