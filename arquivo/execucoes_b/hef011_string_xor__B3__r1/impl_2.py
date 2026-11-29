from typing import List


def string_xor(a: str, b: str) -> str:
    """ Input are two strings a and b consisting only of 1s and 0s.
    Perform binary XOR on these inputs and return result also as a string.
    >>> string_xor('010', '110')
    '100'
    """
    # Estratégia alternativa: converter cada string para inteiro (base 2),
    # aplicar XOR nos inteiros e reconverter para string binária preservando
    # o comprimento da entrada com zeros à esquerda.
    width = max(len(a), len(b))
    if width == 0:
        return ""
    result = int(a, 2) ^ int(b, 2)
    return format(result, "0{}b".format(width))
