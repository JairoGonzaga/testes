def largest_smallest_integers(lst):
    # Abordagem alternativa: uma única passada com reduce-like manual,
    # classificando cada elemento em negativo/positivo via filtro de sinal
    # e mantendo o extremo correspondente sem ordenar a lista.

    def _best(values, pick):
        result = None
        for v in values:
            if result is None or pick(v, result):
                result = v
        return result

    negatives = (x for x in lst if isinstance(x, int) and x < 0)
    positives = (x for x in lst if isinstance(x, int) and x > 0)

    a = _best(negatives, lambda cand, cur: cand > cur)  # maior negativo
    b = _best(positives, lambda cand, cur: cand < cur)  # menor positivo

    return (a, b)
