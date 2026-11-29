def encrypt(s):
    # Shift each letter by 2*2 = 4 positions in the alphabet.
    # Implemented via a translation table built from the alphabet strings,
    # rather than per-character ord/chr arithmetic.
    lower = "abcdefghijklmnopqrstuvwxyz"
    shift = 2 * 2
    rotated = lower[shift:] + lower[:shift]
    table = str.maketrans(lower, rotated)
    return s.translate(table)
