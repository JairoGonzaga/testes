import math


def sum_squares(lst):
    # Estratégia alternativa: mapear cada elemento para seu quadrado após o
    # teto (ceil), acumulando com soma via redução funcional.
    def _ceil_square(x):
        c = math.ceil(x)
        return c * c

    return sum(map(_ceil_square, lst))
