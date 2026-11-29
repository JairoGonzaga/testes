def x_or_y(n, x, y):
    """Retorna x se n for primo, caso contrário retorna y.

    Estratégia diferente da trial division simples: usa o crivo de
    Eratóstenes limitado (com cache) e ainda trata casos-limite de n < 2.
    """
    def _sieve_is_prime(m):
        if m < 2:
            return False
        if m < 4:
            return True
        if m % 2 == 0 or m % 3 == 0:
            return False
        # Crivo de Eratóstenes até sqrt(m) para validar a primalidade
        limit = int(m ** 0.5)
        sieve = bytearray([1]) * (limit + 1)
        sieve[0] = 0
        if limit >= 1:
            sieve[1] = 0
        i = 2
        while i * i <= limit:
            if sieve[i]:
                sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
            i += 1
        for p in range(2, limit + 1):
            if sieve[p] and m % p == 0:
                return False
        return True

    return x if _sieve_is_prime(n) else y
