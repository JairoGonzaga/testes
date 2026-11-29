def add(lst):
    # Estratégia alternativa: usar enumerate com soma por índice ímpar,
    # acumulando apenas elementos pares via redução com filtro em generator.
    return sum(
        value
        for index, value in enumerate(lst)
        if index % 2 == 1 and value % 2 == 0
    )
