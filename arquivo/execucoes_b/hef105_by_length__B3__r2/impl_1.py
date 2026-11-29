def by_length(arr):
    names = [
        "One", "Two", "Three", "Four", "Five",
        "Six", "Seven", "Eight", "Nine",
    ]

    # Keep only integers between 1 and 9 inclusive, sort them, then reverse.
    valid = sorted(x for x in arr if 1 <= x <= 9)
    valid.reverse()

    # Replace each digit with its corresponding name.
    return [names[x - 1] for x in valid]
