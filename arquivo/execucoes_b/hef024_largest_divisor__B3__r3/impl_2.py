def largest_divisor(n: int) -> int:
    """For a given number n, find the largest number that divides n evenly, smaller than n.

    Estratégia alternativa: em vez de testar divisores de n-1 para baixo,
    percorre-se os fatores primos de n e constrói o maior divisor próprio
    como n dividido pelo menor fator primo.
    """
    if n <= 1:
        raise ValueError("n deve ser maior que 1")

    # Menor fator primo de n (n é composto ou primo).
    m = n
    smallest = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            smallest = d
            break
        d += 1
    # Se não achou nenhum divisor até sqrt(n), n é primo: o maior divisor
    # próprio é 1.
    if smallest == n:
        return 1
    # O maior divisor próprio é n / (menor fator primo).
    return n // smallest
