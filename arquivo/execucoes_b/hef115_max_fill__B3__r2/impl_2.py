def max_fill(grid, capacity):
    """
    Conta quantas vezes os baldes precisam ser baixados para esvaziar os poços.

    Estratégia alternativa: em vez de iterar linha a linha somando o total de
    água e aplicando ceil por linha, calculamos a quantidade total de água
    por linha via soma e usamos divisão inteira com arredondamento para cima
    implementado por aritmética inteira (-(-x // c)), evitando math.ceil.
    """

    def ceil_div(a, b):
        # arredondamento para cima em inteiros, sem usar float
        return -(-a // b)

    total = 0
    for row in grid:
        units = sum(1 for cell in row if cell == 1)
        if units:
            total += ceil_div(units, capacity)
    return total
