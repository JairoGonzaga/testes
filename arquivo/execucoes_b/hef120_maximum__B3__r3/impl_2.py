def maximum(arr, k):
    # Estratégia alternativa: contagem por valor (bucket) em vez de ordenação.
    # Como os elementos estão em [-1000, 1000], percorremos os valores de
    # maior para menor, acumulando ocorrências até completar k elementos.
    if k == 0:
        return []

    counts = {}
    for x in arr:
        counts[x] = counts.get(x, 0) + 1

    result = []
    remaining = k
    for value in range(1000, -1001, -1):
        c = counts.get(value, 0)
        if c == 0:
            continue
        take = min(c, remaining)
        result.extend([value] * take)
        remaining -= take
        if remaining == 0:
            break

    # Resultado construído do maior para o menor; a saída deve ser crescente.
    result.reverse()
    return result
