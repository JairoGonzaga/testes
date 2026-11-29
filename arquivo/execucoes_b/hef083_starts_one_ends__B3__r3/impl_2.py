def _count_start_one(n):
    # Números de n dígitos começando com 1: os n-1 dígitos restantes são livres.
    return 10 ** (n - 1)


def _count_end_one(n):
    # Números de n dígitos terminando com 1: primeiro dígito em 1..9,
    # dígitos do meio livres (n-2 posições), último dígito fixo em 1.
    if n == 1:
        return 1  # o único número de 1 dígito que termina em 1 é o próprio 1
    return 9 * 10 ** (n - 2)


def _count_start_and_end_one(n):
    # Começa e termina com 1: apenas os dígitos do meio (n-2) são livres.
    if n == 1:
        return 1  # o número 1 começa e termina com 1
    return 10 ** (n - 2)


def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    return (
        _count_start_one(n)
        + _count_end_one(n)
        - _count_start_and_end_one(n)
    )
