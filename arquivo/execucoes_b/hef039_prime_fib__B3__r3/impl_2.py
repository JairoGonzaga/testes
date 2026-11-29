def prime_fib(n: int):
    # Estratégia alternativa: gerador lazy de Fibonacci filtrado por primalidade,
    # com teste de primalidade por Miller-Rabin determinístico para inteiros de 64 bits.

    def _is_prime(m: int) -> bool:
        if m < 2:
            return False
        small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
        for p in small_primes:
            if m % p == 0:
                return m == p
        d = m - 1
        s = 0
        while d % 2 == 0:
            d //= 2
            s += 1
        for a in small_primes:
            x = pow(a, d, m)
            if x == 1 or x == m - 1:
                continue
            for _ in range(s - 1):
                x = (x * x) % m
                if x == m - 1:
                    break
            else:
                return False
        return True

    def _fib_gen():
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b

    count = 0
    for f in _fib_gen():
        if f >= 2 and _is_prime(f):
            count += 1
            if count == n:
                return f
