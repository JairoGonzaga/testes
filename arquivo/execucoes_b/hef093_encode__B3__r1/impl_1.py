def encode(message):
    vowels = "aeiouAEIOU"
    result = []
    for ch in message:
        if ch.isalpha():
            if ch in vowels:
                # Shift 2 places ahead in the alphabet, preserving case
                base = ord('A') if ch.isupper() else ord('a')
                shifted = chr((ord(ch) - base + 2) % 26 + base)
                ch = shifted
            # Swap case
            ch = ch.swapcase()
        result.append(ch)
    return ''.join(result)
