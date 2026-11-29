import math


def sum_squares(lst):
    # Estratégia alternativa: mapear cada elemento para seu quadrado do teto
    # via redução com functools-like acumulador, sem usar sum() nem expressão direta.
    def _ceil_square(x):
        c = math.ceil(x)
        return c * c

    total = 0
    for value in map(_ceil_square, lst):
        total += value
    return total
