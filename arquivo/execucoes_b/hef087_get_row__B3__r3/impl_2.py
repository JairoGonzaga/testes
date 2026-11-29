def get_row(lst, x):
    # Estratégia alternativa: ordenação global por chave composta.
    # Coletamos todas as coordenadas (linha, coluna) onde o valor é x
    # e depois ordenamos: linha crescente (chave primária) e coluna
    # decrescente (chave secundária). Para isso, negamos a coluna na chave.
    coords = [
        (r, c)
        for r, row in enumerate(lst)
        for c, value in enumerate(row)
        if value == x
    ]
    coords.sort(key=lambda rc: (rc[0], -rc[1]))
    return coords
