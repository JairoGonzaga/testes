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
    # Exemplos resolvidos à mão:
    # factorize(8):  8 / 2 = 4, 4 / 2 = 2, 2 / 2 = 1  -> [2, 2, 2]
    # factorize(25): 25 / 2 não é inteiro; 5 é primo; 25 / 5 = 5, 5 / 5 = 1 -> [5, 5]
    # factorize(70): 70 / 2 = 35; 35 / 3 não; 5 divide 35 -> 7; 7 é primo -> [2, 5, 7]

    factors: List[int] = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors
