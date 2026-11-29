def by_length(arr):
    names = [
        "One", "Two", "Three", "Four", "Five",
        "Six", "Seven", "Eight", "Nine",
    ]
    # Keep only integers between 1 and 9 inclusive, sort, then reverse
    digits = sorted(x for x in arr if 1 <= x <= 9)
    digits.reverse()
    # Replace each digit by its name (digit d -> names[d - 1])
    return [names[d - 1] for d in digits]
