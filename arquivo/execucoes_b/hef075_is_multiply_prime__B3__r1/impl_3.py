def is_multiply_prime(a):
    """Retorna True se a é produto de exatamente 3 primos (com multiplicidade), a < 100."""
    if a < 2:
        return False
    count = 0
    n = a
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            count += 1
            if count > 3:
                return False
        p += 1
    if n > 1:
        count += 1
    return count == 3
