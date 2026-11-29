def search(lst):
    # Estratégia alternativa: ordenar os valores únicos por ordem decrescente
    # e varrer, em vez de contar frequências com um dicionário e iterar.
    # Para cada valor candidato, a contagem é obtida por busca binária
    # sobre a lista ordenada (bisect), evitando um Counter.
    from bisect import bisect_left, bisect_right

    ordenada = sorted(lst)
    unicos_desc = []
    for v in reversed(ordenada):
        if not unicos_desc or unicos_desc[-1] != v:
            unicos_desc.append(v)

    for candidato in unicos_desc:
        if candidato <= 0:
            continue
        frequencia = bisect_right(ordenada, candidato) - bisect_left(ordenada, candidato)
        if frequencia >= candidato:
            return candidato
    return -1
