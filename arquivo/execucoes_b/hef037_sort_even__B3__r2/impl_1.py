def sort_even(l: list):
    evens = sorted(l[::2])
    result = list(l)
    result[::2] = evens
    return result
