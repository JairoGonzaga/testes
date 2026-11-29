def next_smallest(lst):
    # Estratégia alternativa: contagem de valores distintos via set + ordenação,
    # em vez de varrer a lista procurando o menor e o segundo menor.
    if lst is None:
        return None
    distintos = sorted(set(lst))
    if len(distintos) < 2:
        return None
    return distintos[1]
