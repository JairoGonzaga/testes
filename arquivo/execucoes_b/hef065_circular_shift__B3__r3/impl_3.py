def circular_shift(x, shift):
    digits = str(x)
    n = len(digits)
    if shift > n:
        return digits[::-1]
    shift = shift % n if n else 0
    if shift == 0:
        return digits
    return digits[-shift:] + digits[:-shift]
