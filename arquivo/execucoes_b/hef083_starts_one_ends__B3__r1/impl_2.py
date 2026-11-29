def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    # Caso-limite: o único número de 1 dígito positivo que começa ou termina
    # com 1 é o próprio 1.
    if n == 1:
        return 1

    # Começam com 1: primeiro dígito fixo, demais n-1 dígitos livres.
    starts = 10 ** (n - 1)
    # Terminam com 1: primeiro dígito em 1..9 (9 opções), n-2 dígitos do
    # meio livres, último dígito fixo em 1.
    ends = 9 * 10 ** (n - 2)
    # Começam e terminam com 1: n-2 dígitos do meio livres.
    both = 10 ** (n - 2)

    return starts + ends - both
