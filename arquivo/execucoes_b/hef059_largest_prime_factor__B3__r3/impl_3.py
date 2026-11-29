def largest_prime_factor(n: int):
    # Exemplos resolvidos à mão:
    # n = 13195 = 5 * 7 * 13 * 29 -> maior fator primo = 29
    # n = 2048 = 2^11 -> maior fator primo = 2
    # n = 12 = 2^2 * 3 -> maior fator primo = 3
    #
    # Estratégia: dividir n pelo menor fator primo repetidamente;
    # o último fator removido é o maior primo.
    largest = None
    d = 2
    while d * d <= n:
        while n % d == 0:
            largest = d
            n //= d
        d += 1
    if n > 1:
        largest = n
    return largest
