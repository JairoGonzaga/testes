def sort_array(arr):
    # Estratégia alternativa: agrupar por popcount (baldes) e ordenar
    # cada balde pelo valor decimal, depois concatenar pelos baldes em ordem.
    def popcount(x):
        return bin(x).count('1')

    buckets = {}
    for x in arr:
        buckets.setdefault(popcount(x), []).append(x)

    result = []
    for k in sorted(buckets):
        result.extend(sorted(buckets[k]))
    return result
