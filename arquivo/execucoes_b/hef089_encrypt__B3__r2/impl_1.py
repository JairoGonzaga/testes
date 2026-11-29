def encrypt(s):
    """Rotate each lowercase letter forward by 2*2 = 4 positions in the alphabet."""
    result = []
    for ch in s:
        if 'a' <= ch <= 'z':
            result.append(chr((ord(ch) - ord('a') + 4) % 26 + ord('a')))
        else:
            result.append(ch)
    return ''.join(result)
