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
    # Estratégia alternativa: divisão por 2 e depois por ímpares (6k±1 não é necessário aqui),
    # reduzindo o número progressivamente via "menor divisor" encontrado por varredura crescente.
    factors: List[int] = []
    remaining = n

    # Fatores 2 separadamente (tratamento do único primo par)
    while remaining % 2 == 0 and remaining > 0:
        factors.append(2)
        remaining //= 2

    # Varredura apenas com candidatos ímpares; o primeiro candidato que divide
    # o restante é necessariamente primo, pois todos os menores já foram removidos.
    candidate = 3
    while candidate * candidate <= remaining:
        while remaining % candidate == 0:
            factors.append(candidate)
            remaining //= candidate
        candidate += 2

    # Se sobrou um valor maior que 1, ele é primo.
    if remaining > 1:
        factors.append(remaining)

    return factors
