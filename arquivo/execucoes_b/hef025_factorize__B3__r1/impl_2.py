from typing import List


def factorize(n: int) -> List[int]:
    """ Return list of prime factors of given integer in the order from smallest to largest.
    Each of the factors should be listed number of times corresponding to how many times it appeares in factorization.
    Input number should be equal to the product of all factors
    >>> factorize(8)
    [2, 2, 2]
    >>> factorize(25)
    [5, 5]
    >>> factorize(70)
    [2, 5, 7]
    """
    # Estratégia alternativa: remove potências de 2 via bit-trick (n & -n),
    # depois testa apenas divisores ímpares a partir de 3 com passo 2,
    # e por fim trata o cofator restante como primo (se > 1).
    factors: List[int] = []
    if n < 2:
        return factors

    # Fatores 2 pela propriedade do menor bit ligado.
    while n & 1 == 0:
        factors.append(2)
        n >>= 1

    d = 3
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 2

    if n > 1:
        factors.append(n)

    return factors
