def string_xor(a: str, b: str) -> str:
    """ Input are two strings a and b consisting only of 1s and 0s.
    Perform binary XOR on these inputs and return result also as a string.
    >>> string_xor('010', '110')
    '100'
    """
    # Estratégia alternativa: conversão para inteiros via int(), XOR bit a bit
    # e reconversão para string binária preservando o comprimento original.
    n = len(a)
    value = int(a, 2) ^ int(b, 2)
    return format(value, f"0{n}b")
