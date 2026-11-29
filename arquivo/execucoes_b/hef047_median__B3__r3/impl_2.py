def median(l: list):
    """Return median of elements in the list l.
    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    15.0
    """
    # Estratégia alternativa: sem ordenar a lista inteira, usando um
    # contador de frequência (histograma) e varredura dos valores em ordem.
    n = len(l)
    if n == 0:
        raise ValueError("median() arg is an empty sequence")

    counts = {}
    for x in l:
        counts[x] = counts.get(x, 0) + 1

    # Posições (base 0) dos elementos centrais na sequência ordenada.
    lo_idx = (n - 1) // 2
    hi_idx = n // 2

    lo_val = None
    hi_val = None
    seen = 0
    for value in sorted(counts):  # apenas valores distintos são ordenados
        c = counts[value]
        # Índices cobertos por este valor: [seen, seen + c - 1]
        if lo_val is None and seen <= lo_idx < seen + c:
            lo_val = value
        if hi_val is None and seen <= hi_idx < seen + c:
            hi_val = value
            break
        seen += c

    if n % 2 == 1:
        return lo_val
    return (lo_val + hi_val) / 2
