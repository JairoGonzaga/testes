def largest_divisor(n: int) -> int:
    """For a given number n, find the largest number that divides n evenly, smaller than n.

    Estratégia alternativa: em vez de testar divisores de n-1 para baixo,
    encontramos o menor fator primo de |n| e retornamos |n| // menor_primo.
    Isso fornece o maior divisor próprio (menor que n).
    """
    m = abs(n)
    if m <= 1:
        # Sem divisor próprio positivo estritamente menor que n para n in {0, 1, -1}
        # tratamos como não definido; retornamos 1 para n > 1 não se aplica aqui.
        raise ValueError("largest_divisor não definido para n em {-1, 0, 1}")

    # Menor fator primo de m
    smallest_prime = m
    f = 2
    while f * f <= m:
        if m % f == 0:
            smallest_prime = f
            break
        f += 1

    # Para primos, o maior divisor próprio é 1
    return m // smallest_prime
