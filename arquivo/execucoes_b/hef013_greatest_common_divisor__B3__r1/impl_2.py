def greatest_common_divisor(a: int, b: int) -> int:
    """ Return a greatest common divisor of two integers a and b
    >>> greatest_common_divisor(3, 5)
    1
    >>> greatest_common_divisor(25, 15)
    5
    """
    # Estratégia alternativa: subtração repetida (algoritmo de Euclides por subtração),
    # em vez do resto de divisão usado no caso comum.
    x, y = abs(a), abs(b)
    if x == 0:
        return y
    if y == 0:
        return x
    while x != y:
        if x > y:
            x -= y
        else:
            y -= x
    return x
