def max_fill(grid, capacity):
    # Estratégia alternativa: soma por coluna (transposição implícita) em vez de
    # iterar linha a linha. Para cada poço (linha), o número de baldes é
    # ceil(unidades / capacidade); somamos isso via contagem de unidades por
    # linha processada como um fluxo de inteiros.
    def _units_per_row(g):
        return (sum(row) for row in g)

    def _ceil_div(a, b):
        return -(-a // b)

    total = 0
    for units in _units_per_row(grid):
        total += _ceil_div(units, capacity)
    return total
