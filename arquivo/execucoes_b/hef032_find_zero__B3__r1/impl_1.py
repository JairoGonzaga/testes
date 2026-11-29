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
    # Bisseção com expansão de intervalo: procura um intervalo [a, b] com sinais
    # opostos de poly e refina até encontrar um zero.
    a, b = -1.0, 1.0
    fa, fb = poly(xs, a), poly(xs, b)
    while fa * fb > 0:
        a *= 2
        b *= 2
        fa, fb = poly(xs, a), poly(xs, b)
        if abs(a) > 1e100:
            break
    for _ in range(200):
        m = (a + b) / 2
        fm = poly(xs, m)
        if fm == 0:
            return m
        if fa * fm < 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
    return (a + b) / 2
