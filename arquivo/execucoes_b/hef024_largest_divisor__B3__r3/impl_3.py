def largest_divisor(n: int) -> int:
    """ For a given number n, find the largest number that divides n evenly, smaller than n
    >>> largest_divisor(15)
    5
    """
    # Exemplos resolvidos à mão:
    # n = 15: divisores menores que 15 são 1, 3, 5 -> maior é 5
    # n = 12: divisores menores que 12 são 1, 2, 3, 4, 6 -> maior é 6
    # n = 7 (primo): único divisor menor que 7 é 1 -> resultado 1
    for d in range(n - 1, 0, -1):
        if n % d == 0:
            return d
    return 1
