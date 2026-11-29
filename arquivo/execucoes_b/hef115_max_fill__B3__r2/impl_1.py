import math


def max_fill(grid, capacity):
    """
    Retorna o número de vezes que os baldes precisam ser baixados para
    esvaziar todos os poços. Cada linha é um poço, cada 1 é uma unidade
    de água, e cada balde tem capacidade `capacity`.
    """
    total_lowerings = 0
    for row in grid:
        water_units = sum(row)
        total_lowerings += math.ceil(water_units / capacity)
    return total_lowerings
