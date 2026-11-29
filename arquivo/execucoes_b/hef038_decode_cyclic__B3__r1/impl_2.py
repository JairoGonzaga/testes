def decode_cyclic(s: str):
    """
    takes as input string encoded with encode_cyclic function. Returns decoded string.
    """
    # Abordagem alternativa: processa a string por índices absolutos.
    # Em cada bloco completo de 3 caracteres, o caractere da posição 0 do bloco
    # original foi movido para o fim; logo, na decodificação, o último caractere
    # do bloco volta para o início.
    chars = list(s)
    n = len(chars)
    for start in range(0, n, 3):
        end = start + 3
        if end <= n:
            last = chars[end - 1]
            for j in range(end - 1, start, -1):
                chars[j] = chars[j - 1]
            chars[start] = last
    return "".join(chars)
