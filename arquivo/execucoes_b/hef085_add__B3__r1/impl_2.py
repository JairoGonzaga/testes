def add(lst):
    # Estratégia diferente: soma via enumerate com filtro funcional,
    # em vez de iteração por índice ou range com passo.
    return sum(
        value
        for index, value in enumerate(lst)
        if index % 2 == 1 and value % 2 == 0
    )
