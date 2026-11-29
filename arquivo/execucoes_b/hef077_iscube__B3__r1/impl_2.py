def iscube(a):
    # Estratégia alternativa: busca binária sobre a raiz cúbica inteira,
    # em vez de cálculo por ponto flutuante ou arredondamento.
    if a == 0:
        return True

    # Trabalha com o módulo e restaura o sinal ao final,
    # pois o cubo de um inteiro negativo é negativo.
    sinal = -1 if a < 0 else 1
    alvo = abs(a)

    lo, hi = 0, alvo
    while lo <= hi:
        meio = (lo + hi) // 2
        cubo = meio * meio * meio
        if cubo == alvo:
            return True
        if cubo < alvo:
            lo = meio + 1
        else:
            hi = meio - 1
    return False
