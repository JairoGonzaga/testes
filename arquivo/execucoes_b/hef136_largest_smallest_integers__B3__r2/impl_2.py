def largest_smallest_integers(lst):
    # Estratégia alternativa: uma única passada com reduce-like manual,
    # classificando cada elemento em negativo / positivo e mantendo
    # os extremos relevantes (maior negativo e menor positivo).

    def _classify(x):
        # Retorna 'neg', 'pos' ou None (zero e não-inteiros são ignorados)
        if isinstance(x, bool):
            return None
        if not isinstance(x, int):
            return None
        if x < 0:
            return 'neg'
        if x > 0:
            return 'pos'
        return None

    def _fold(acc, x):
        kind = _classify(x)
        if kind is None:
            return acc
        a, b = acc
        if kind == 'neg':
            a = x if a is None or x > a else a
        else:
            b = x if b is None or x < b else b
        return (a, b)

    result = (None, None)
    for item in lst:
        result = _fold(result, item)
    return result
