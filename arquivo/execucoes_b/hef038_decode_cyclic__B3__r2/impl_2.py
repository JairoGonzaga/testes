def decode_cyclic(s: str):
    """
    takes as input string encoded with encode_cyclic function. Returns decoded string.
    """
    # Decomposição alternativa: usa índices de bloco e reconstrói cada grupo
    # de 3 caracteres movendo o último caractere para a frente (rotação à direita),
    # o inverso exato da rotação à esquerda feita por encode_cyclic.
    # Grupos com menos de 3 caracteres permanecem inalterados.
    n = len(s)
    out = []
    for start in range(0, n, 3):
        block = s[start:start + 3]
        if len(block) == 3:
            out.append(block[2] + block[0] + block[1])
        else:
            out.append(block)
    return "".join(out)
