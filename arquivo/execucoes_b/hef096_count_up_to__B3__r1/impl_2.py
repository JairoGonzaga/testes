def count_up_to(n):
    # Estratégia diferente do crivo tradicional: gera primos incrementalmente
    # verificando divisibilidade apenas pelos primos já encontrados até sqrt(candidato).
    primes = []
    candidate = 2
    while candidate < n:
        is_prime = True
        for p in primes:
            if p * p > candidate:
                break
            if candidate % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
        candidate += 1
    return primes
