def maximum(arr, k):
    """
    Retorna uma lista ordenada (crescente) com os k maiores inteiros de arr.
    Estratégia alternativa: contagem por valor (counting sort limitado ao
    intervalo [-1000, 1000]) em vez de ordenar a lista inteira.
    """
    if k == 0:
        return []

    # Contagem de ocorrências de cada valor (offset de 1000 para índices não negativos)
    OFFSET = 1000
    counts = [0] * 2001
    for x in arr:
        counts[x + OFFSET] += 1

    # Percorre dos maiores valores para os menores, coletando k elementos
    selected = []
    remaining = k
    for idx in range(2000, -1, -1):
        if remaining == 0:
            break
        take = min(counts[idx], remaining)
        if take:
            selected.extend([idx - OFFSET] * take)
            remaining -= take

    # Saída deve estar ordenada crescentemente
    selected.reverse()
    return selected
