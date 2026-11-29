def by_length(arr):
    names = [
        "One", "Two", "Three", "Four", "Five",
        "Six", "Seven", "Eight", "Nine",
    ]
    # Keep only integers between 1 and 9 inclusive, sort them ascending
    digits = sorted(x for x in arr if 1 <= x <= 9)
    # Reverse the sorted result
    digits.reverse()
    # Replace each digit by its name (digit d -> names[d - 1])
    return [names[d - 1] for d in digits]
