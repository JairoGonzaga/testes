def x_or_y(n, x, y):
    # Estratégia alternativa: em vez de testar divisores até sqrt(n),
    # usamos um crivo de Eratóstenes limitado a n (ainda assim sem
    # a verificação trial-division tradicional) e consultamos o resultado.
    def _is_prime_by_sieve(m):
        if m < 2:
            return False
        if m < 4:
            return True
        sieve = [True] * (m + 1)
        sieve[0] = sieve[1] = False
        i = 2
        while i * i <= m:
            if sieve[i]:
                for multiple in range(i * i, m + 1, i):
                    sieve[multiple] = False
            i += 1
        return sieve[m]

    return x if _is_prime_by_sieve(n) else y
