from fractions import Fraction


def triangle_area(a, h):
    """Given length of a side and high return area for a triangle.
    >>> triangle_area(5, 3)
    7.5
    """
    # Estratégia alternativa: calcular com Fraction para precisão exata
    # (base * altura) / 2, depois converter para float no retorno.
    area = Fraction(a) * Fraction(h) / 2
    return float(area)
