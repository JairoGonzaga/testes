def largest_prime_factor(n: int):
    # Estratégia alternativa: remove todos os fatores 2 primeiro e depois
    # testa apenas divisores ímpares (6k±1), mantendo o maior fator encontrado.
    # Como n não é primo e n > 1, o fator primo máximo sempre é encontrado.
    largest = 1
    while n % 2 == 0:
        largest = 2
        n //= 2
    d = 3
    while d * d <= n:
        while n % d == 0:
            largest = d
            n //= d
        d += 2
    if n > 1:
        largest = n
    return largest
