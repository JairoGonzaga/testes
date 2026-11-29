def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    if n == 1:
        # Único número de 1 dígito que começa ou termina com 1 é o próprio 1.
        return 1
    # Começa com 1: 10^(n-1) números.
    # Termina com 1: 9 * 10^(n-2) números (primeiro dígito de 1 a 9, meio livre).
    # Ambos (começa e termina com 1): 10^(n-2) números.
    starts = 10 ** (n - 1)
    ends = 9 * 10 ** (n - 2)
    both = 10 ** (n - 2)
    return starts + ends - both
