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
    # Estratégia alternativa: divisão por 2 e depois por ímpares, usando
    # um dicionário de expoentes (decomposição em potências de primos)
    # seguida de expansão ordenada.
    exponents = {}
    m = n

    # Fatores primos 2
    while m % 2 == 0:
        exponents[2] = exponents.get(2, 0) + 1
        m //= 2

    # Candidatos ímpares, com limite de raiz quadrada
    d = 3
    while d * d <= m:
        while m % d == 0:
            exponents[d] = exponents.get(d, 0) + 1
            m //= d
        d += 2

    # Sobra um primo maior que 1
    if m > 1:
        exponents[m] = exponents.get(m, 0) + 1

    result: List[int] = []
    for prime in sorted(exponents):
        result.extend([prime] * exponents[prime])
    return result
