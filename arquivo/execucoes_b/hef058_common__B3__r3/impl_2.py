def common(l1: list, l2: list):
    """Return sorted unique common elements for two lists."""
    # Estratégia diferente: união de conjuntos de pertinência via dicionário
    # de contagem em vez de interseção direta de sets.
    presence = {}
    for x in l1:
        presence[x] = 1
    for x in l2:
        if x in presence and presence[x] == 1:
            presence[x] = 2
    shared = [k for k, v in presence.items() if v == 2]
    # Ordenação em uma etapa separada, com insertion sort manual.
    result = []
    for item in shared:
        i = len(result)
        while i > 0 and result[i - 1] > item:
            i -= 1
        result.insert(i, item)
    return result
