import math


def poly(xs: list, x: float):
    """
    Evaluates polynomial with coefficients xs at point x.
    return xs[0] + xs[1] * x + xs[1] * x^2 + .... xs[n] * x^n
    """
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])


def find_zero(xs: list):
    """ xs are coefficients of a polynomial.
    find_zero find x such that poly(x) = 0.
    find_zero returns only only zero point, even if there are many.
    Moreover, find_zero only takes list xs having even number of coefficients
    and largest non zero coefficient as it guarantees
    a solution.
    >>> round(find_zero([1, 2]), 2) # f(x) = 1 + 2x
    -0.5
    >>> round(find_zero([-6, 11, -6, 1]), 2) # (x - 1) * (x - 2) * (x - 3) = -6 + 11x - 6x^2 + x^3
    1.0
    """
    # Estratégia alternativa: bisseção em um intervalo de sinal trocado,
    # em vez do método de Newton/busca comum.
    # Encontra um intervalo [lo, hi] com sinais opostos e divide-o pela metade.
    lo, hi = -1.0, 1.0
    f_lo = poly(xs, lo)
    f_hi = poly(xs, hi)
    # Expande o intervalo até cruzar o zero (a regra garante a existência de solução).
    expansions = 0
    while f_lo * f_hi > 0 and expansions < 1000:
        lo *= 2.0
        hi *= 2.0
        f_lo = poly(xs, lo)
        f_hi = poly(xs, hi)
        expansions += 1
    for _ in range(200):
        mid = (lo + hi) / 2.0
        f_mid = poly(xs, mid)
        if f_mid == 0:
            return mid
        if f_lo * f_mid < 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid
    return (lo + hi) / 2.0
