def encode(message):
    vowels = "aeiouAEIOU"
    result = []
    for ch in message:
        if ch.isalpha():
            if ch in vowels:
                # Replace vowel with the letter 2 places ahead in the alphabet
                base = ord('a') if ch.islower() else ord('A')
                shifted = chr((ord(ch) - base + 2) % 26 + base)
                ch = shifted
            # Swap case
            ch = ch.swapcase()
        result.append(ch)
    return ''.join(result)
