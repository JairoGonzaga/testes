import math


def sum_squares(lst):
    # Estratégia diferente: map + generator com redução via sum de quadrados
    # calculados a partir do teto de cada elemento (math.ceil arredonda para cima,
    # inclusive para negativos: ceil(-2.4) == -2).
    return sum(map(lambda x: math.ceil(x) ** 2, lst))
