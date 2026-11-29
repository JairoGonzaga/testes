def largest_prime_factor(n: int):
    # Exemplos resolvidos à mão:
    # n = 13195 = 5 * 7 * 13 * 29 -> maior fator primo = 29
    # n = 2048 = 2^11 -> maior fator primo = 2
    # n = 84 = 2^2 * 3 * 7 -> maior fator primo = 7
    #
    # Estratégia: dividir n pelo menor fator primo repetidamente,
    # guardando o último divisor usado (que é o maior, pois os fatores
    # são encontrados em ordem crescente).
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


if __name__ == "__main__":
    assert largest_prime_factor(13195) == 29
    assert largest_prime_factor(2048) == 2
    assert largest_prime_factor(84) == 7
