def encrypt(s):
    # Shift each letter by 2*2 = 4 positions in the alphabet.
    # Non-letter characters are left unchanged.
    # Implemented via a precomputed translation table rather than per-character arithmetic.
    import string

    shift = 2 * 2
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    table = str.maketrans(
        lower + upper,
        lower[shift:] + lower[:shift] + upper[shift:] + upper[:shift],
    )
    return s.translate(table)
