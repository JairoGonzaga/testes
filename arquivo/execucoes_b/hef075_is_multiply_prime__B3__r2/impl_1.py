def is_multiply_prime(a):
    """Retorna True se `a` é o produto de exatamente 3 números primos (com repetição permitida).

    Assume-se a < 100, conforme a especificação.
    """
    def is_prime(n):
        if n < 2:
            return False
        i = 2
        while i * i <= n:
            if n % i == 0:
                return False
            i += 1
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
