def largest_prime_factor(n: int):
    # Estratégia diferente do trial division ascendente simples:
    # remove todos os fatores 2 primeiro e depois percorre apenas ímpares,
    # mantendo o maior primo encontrado. Como n não é primo e n > 1,
    # o último fator restante (se > 1) é o maior primo.
    largest = None
    while n % 2 == 0:
        largest = 2
        n //= 2
    f = 3
    while f * f <= n:
        while n % f == 0:
            largest = f
            n //= f
        f += 2
    if n > 1:
        largest = n
    return largest
