def encrypt(s):
    # Desloca cada letra 2*2 = 4 posições no alfabeto, com rotação.
    # 'hi' -> 'lm'; 'gf' -> 'kj'; 'z' -> 'd'
    shift = 2 * 2
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = []
    for ch in s:
        if ch in alphabet:
            idx = (alphabet.index(ch) + shift) % 26
            result.append(alphabet[idx])
        else:
            result.append(ch)
    return "".join(result)
