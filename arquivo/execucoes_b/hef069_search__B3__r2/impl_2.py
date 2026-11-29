def search(lst):
    # Abordagem alternativa: ordenar os valores e percorrer os grupos de iguais,
    # em vez de montar um dicionário de frequências.
    if not lst:
        return -1

    ordenados = sorted(lst, reverse=True)
    melhor = -1
    i = 0
    n = len(ordenados)
    while i < n:
        valor = ordenados[i]
        j = i
        while j < n and ordenados[j] == valor:
            j += 1
        frequencia = j - i
        if valor > 0 and frequencia >= valor:
            # Como a lista está em ordem decrescente, o primeiro valor válido é o maior.
            return valor
        i = j
    return melhor
