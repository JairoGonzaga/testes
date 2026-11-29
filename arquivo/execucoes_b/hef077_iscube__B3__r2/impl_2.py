def iscube(a):
    # Estratégia alternativa: busca binária pela raiz cúbica inteira,
    # tratando o sinal separadamente em vez de usar round(abs(a) ** (1/3)).
    if a == 0:
        return True

    sinal = -1 if a < 0 else 1
    m = abs(a)

    lo, hi = 0, m
    while lo <= hi:
        meio = (lo + hi) // 2
        cubo = meio * meio * meio
        if cubo == m:
            return True
        if cubo < m:
            lo = meio + 1
        else:
            hi = meio - 1
    return False
