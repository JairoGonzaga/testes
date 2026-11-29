def maximum(arr, k):
    """
    Retorna uma lista ordenada (crescente) com os k maiores elementos de arr.
    Estratégia alternativa: contagem por bucket (faixa fixa [-1000, 1000])
    em vez de ordenação completa.
    """
    if k == 0:
        return []

    # Contagem de ocorrências para cada valor possível no intervalo [-1000, 1000]
    counts = [0] * 2001
    for x in arr:
        counts[x + 1000] += 1

    # Percorre do maior para o menor valor, coletando até k elementos
    selected = []
    remaining = k
    for idx in range(2000, -1, -1):
        if remaining == 0:
            break
        take = min(counts[idx], remaining)
        if take:
            selected.extend([idx - 1000] * take)
            remaining -= take

    # Resultado deve estar em ordem crescente
    selected.reverse()
    return selected
