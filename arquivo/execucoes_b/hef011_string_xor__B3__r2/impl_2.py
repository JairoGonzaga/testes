def string_xor(a: str, b: str) -> str:
    """Input are two strings a and b consisting only of 1s and 0s.
    Perform binary XOR on these inputs and return result also as a string.
    >>> string_xor('010', '110')
    '100'
    """
    # Estratégia alternativa: XOR via inteiros em vez de iterar caractere a caractere.
    # Converte cada string binária para int, aplica XOR e formata de volta com
    # a mesma largura da entrada (preservando zeros à esquerda).
    width = max(len(a), len(b))
    value = int(a, 2) ^ int(b, 2)
    return format(value, f"0{width}b")
