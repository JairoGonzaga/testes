def encode(message):
    import string

    vowels = "aeiouAEIOU"
    shifted = {}
    for v in vowels:
        base = v.lower()
        idx = string.ascii_lowercase.index(base)
        target = string.ascii_lowercase[(idx + 2) % 26]
        shifted[ord(v)] = target if v.islower() else target.upper()

    table = str.maketrans(shifted)
    return message.translate(table).swapcase()
