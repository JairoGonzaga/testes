# Exemplos resolvidos à mão (conforme as regras):
# 1) a='010', b='110'
#    0^1=1, 1^1=0, 0^0=0  -> '100'
# 2) a='1111', b='0000'
#    1^0=1 em cada posição -> '1111'
# 3) a='101', b='101'
#    1^1=0, 0^0=0, 1^1=0  -> '000'


def string_xor(a: str, b: str) -> str:
    """ Input are two strings a and b consisting only of 1s and 0s.
    Perform binary XOR on these inputs and return result also as a string.
    >>> string_xor('010', '110')
    '100'
    """
    return ''.join('1' if x != y else '0' for x, y in zip(a, b))
