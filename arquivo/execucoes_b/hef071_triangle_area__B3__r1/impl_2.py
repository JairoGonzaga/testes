def triangle_area(a, b, c):
    # Estratégia alternativa: usar a fórmula de Heron via produto de termos
    # (16·A² = (a+b+c)(-a+b+c)(a-b+c)(a+b-c)) em vez de semi-perímetro direto.
    def _is_valid(x, y, z):
        # Desigualdade triangular: a soma de quaisquer dois lados > terceiro lado.
        return (x + y > z) and (x + z > y) and (y + z > x) and x > 0 and y > 0 and z > 0

    if not _is_valid(a, b, c):
        return -1

    product = (a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)
    area = (product ** 0.5) / 4
    return round(area, 2)
