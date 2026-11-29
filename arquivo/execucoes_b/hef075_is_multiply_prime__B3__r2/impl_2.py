def is_multiply_prime(a):
    """Retorna True se 'a' (< 100) é o produto de exatamente 3 números primos
    (com repetição permitida), e False caso contrário.

    Estratégia alternativa: em vez de testar primos e dividir de forma
    recursiva, gera-se a tabela de "fatores primos mínimos" (menor fator
    primo de cada inteiro até 100) por crivo, e então fatora 'a' contando
    os fatores, verificando se o total é exatamente 3.
    """
    # Casos fora do domínio ou inválidos: não podem ser produto de 3 primos.
    if not isinstance(a, int) or isinstance(a, bool):
        return False
    if a < 2 or a >= 100:
        return False

    # Crivo de menor fator primo para inteiros em [0, 100).
    smallest = list(range(100))
    for i in range(2, 10):
        if smallest[i] == i:
            for j in range(i * i, 100, i):
                if smallest[j] == j:
                    smallest[j] = i

    # Fatoração contando quantos fatores primos (com multiplicidade) existem.
    count = 0
    n = a
    while n > 1:
        n //= smallest[n]
        count += 1
        if count > 3:
            return False

    return count == 3
