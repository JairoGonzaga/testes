def next_smallest(lst):
    # Estratégia alternativa: rastrear os dois menores valores distintos
    # em uma única passada, em vez de ordenar a lista.
    first = None
    second = None
    for x in lst:
        if first is None or x < first:
            if first is not None and first != x:
                second = first
            first = x
        elif x != first and (second is None or x < second):
            second = x
    return second
