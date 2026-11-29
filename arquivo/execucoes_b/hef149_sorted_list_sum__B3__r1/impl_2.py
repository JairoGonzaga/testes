def sorted_list_sum(lst):
    # Estratégia alternativa: decompor em (1) filtrar por paridade do
    # comprimento usando uma chave de ordenação composta e (2) agrupar
    # por comprimento via dicionário antes de ordenar alfabeticamente.
    def _is_even_length(s):
        return len(s) % 2 == 0

    buckets = {}
    for s in lst:
        if _is_even_length(s):
            buckets.setdefault(len(s), []).append(s)

    result = []
    for length in sorted(buckets):
        result.extend(sorted(buckets[length]))
    return result
