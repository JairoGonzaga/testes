def is_multiply_prime(a):
    """Retorna True se a é o produto de exatamente 3 números primos (com repetição), False caso contrário.
    Assume a < 100.
    """
    def is_prime(n):
        if n < 2:
            return False
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                return False
        return True

    count = 0
    remaining = a
    for p in range(2, remaining + 1):
        while remaining % p == 0 and is_prime(p):
            remaining //= p
            count += 1
            if count > 3:
                return False
    return count == 3 and remaining == 1
