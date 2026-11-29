def common(l1: list, l2: list):
    # Estratégia alternativa: interseção via conjuntos de posições de uma varredura
    # ordenada (merge-like) em vez de set intersection direta.
    a = sorted(set(l1))
    b = sorted(set(l2))
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return result
