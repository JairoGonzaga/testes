def next_smallest(lst):
    # Estratégia alternativa: contagem de valores distintos via set,
    # depois localizar o segundo menor valor distinto por varredura.
    if not lst:
        return None

    distintos = set(lst)
    if len(distintos) < 2:
        return None

    menor = None
    segundo = None
    for valor in distintos:
        if menor is None or valor < menor:
            segundo = menor
            menor = valor
        elif segundo is None or valor < segundo:
            segundo = valor

    return segundo
