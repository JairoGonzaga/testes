def is_prime(n):
    """Return true if a given number is prime, and false otherwise."""
    # Estratégia alternativa: testar divisibilidade apenas por 2 e 3 e,
    # a partir de 5, por candidatos da forma 6k - 1 e 6k + 1.
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    k = 5
    while k * k <= n:
        if n % k == 0 or n % (k + 2) == 0:
            return False
        k += 6
    return True
