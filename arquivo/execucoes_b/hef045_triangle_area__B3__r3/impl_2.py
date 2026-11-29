from fractions import Fraction


def triangle_area(a, h):
    # Área = (base * altura) / 2, calculada via Fraction para precisão exata
    # e convertida para float ao final, preservando o tipo de retorno esperado.
    return float(Fraction(a) * Fraction(h) / 2)
