def greatest_common_divisor(a: int, b: int) -> int:
    """ Return a greatest common divisor of two integers a and b
    >>> greatest_common_divisor(3, 5)
    1
    >>> greatest_common_divisor(25, 15)
    5
    """
    # Estratégia diferente do algoritmo de Euclides clássico (resto):
    # usa a subtração repetida com redução por potências de 2 (algoritmo binário de Stein).
    a, b = abs(a), abs(b)
    if a == 0:
        return b
    if b == 0:
        return a

    # Conta o fator 2 comum às duas entradas.
    shift = 0
    while ((a | b) & 1) == 0:
        a >>= 1
        b >>= 1
        shift += 1

    # Remove fatores 2 de 'a' até ficar ímpar.
    while (a & 1) == 0:
        a >>= 1

    while b != 0:
        while (b & 1) == 0:
            b >>= 1
        # Garante a <= b e subtrai (ambos ímpares, diferença é par).
        if a > b:
            a, b = b, a
        b -= a

    return a << shift
