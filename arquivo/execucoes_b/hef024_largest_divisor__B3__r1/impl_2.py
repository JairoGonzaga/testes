def largest_divisor(n: int) -> int:
    """For a given number n, find the largest number that divides n evenly, smaller than n.

    Estratégia alternativa: em vez de iterar de n-1 para baixo, procuramos o
    menor fator primo p de |n| e retornamos |n| // p. Esse quociente é o maior
    divisor próprio de n (para n com fator primo, |n|/p é o maior divisor
    menor que |n|).
    """
    m = abs(n)
    if m <= 1:
        # Não há divisor próprio positivo estritamente menor que n
        # (para n = 1 ou 0, a regra não define um valor útil; retornamos 1 para n > 1
        # e o caso degenerado para os demais).
        return 1 if n == 0 else 1

    # Encontra o menor fator primo de m
    p = None
    if m % 2 == 0:
        p = 2
    else:
        f = 3
        while f * f <= m:
            if m % f == 0:
                p = f
                break
            f += 2
        if p is None:
            # m é primo: o único divisor próprio positivo é 1
            p = m

    return m // p
