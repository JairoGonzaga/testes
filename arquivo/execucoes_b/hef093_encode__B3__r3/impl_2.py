def encode(message):
    vowels = "aeiouAEIOU"
    # Mapeia cada vogal para a letra 2 posições à frente, preservando a caixa
    shifted = {}
    for v in vowels:
        base = ord(v.lower()) + 2
        if v.isupper():
            shifted[ord(v)] = chr(base).upper()
        else:
            shifted[ord(v)] = chr(base)
    substituted = message.translate(shifted)
    return substituted.swapcase()
