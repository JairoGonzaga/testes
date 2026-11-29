def _count_starting_with_one(n):
    # Inteiros de n dígitos que começam com 1: intervalo [10^(n-1), 2*10^(n-1) - 1]
    lo = 10 ** (n - 1)
    hi = 2 * 10 ** (n - 1) - 1
    return hi - lo + 1


def _count_ending_with_one(n):
    # Inteiros de n dígitos que terminam com 1 (último dígito == 1)
    if n == 1:
        return 1  # o único número de 1 dígito com último dígito 1 é o próprio 1
    # Prefixos de n-1 dígitos válidos: [10^(n-2), 10^(n-1) - 1] -> 9*10^(n-2) valores
    prefix_lo = 10 ** (n - 2)
    prefix_hi = 10 ** (n - 1) - 1
    return prefix_hi - prefix_lo + 1


def _count_both(n):
    # Começa e termina com 1
    if n == 1:
        return 1  # o número 1
    # Miolo de n-2 dígitos livres: 10^(n-2) combinações
    return 10 ** (n - 2)


def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    return _count_starting_with_one(n) + _count_ending_with_one(n) - _count_both(n)
