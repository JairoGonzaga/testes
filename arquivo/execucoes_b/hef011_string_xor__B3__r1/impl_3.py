def string_xor(a: str, b: str) -> str:
    """ Input are two strings a and b consisting only of 1s and 0s.
    Perform binary XOR on these inputs and return result also as a string.
    >>> string_xor('010', '110')
    '100'
    """
    # Exemplo 1 (à mão): a='010', b='110'
    #   0^1=1, 1^1=0, 0^0=0  ->  '100'
    # Exemplo 2 (à mão): a='1111', b='0000'
    #   1^0=1 em cada posição -> '1111'
    # Exemplo 3 (à mão): a='1010', b='1010'
    #   1^1=0, 0^0=0, 1^1=0, 0^0=0 -> '0000'
    return ''.join('1' if x != y else '0' for x, y in zip(a, b))
