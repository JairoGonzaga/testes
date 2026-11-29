import math


def triangle_area(a, b, c):
    # Estratégia alternativa: validação por ordenação dos lados.
    # Após ordenar, um triângulo é válido quando o menor + o médio > o maior
    # (equivale a "a soma de quaisquer dois lados é maior que o terceiro").
    x, y, z = sorted((a, b, c))
    if not (x + y > z):
        return -1

    # Fórmula de Heron com o semiperímetro.
    s = (a + b + c) / 2
    area_sq = s * (s - a) * (s - b) * (s - c)
    # Protege contra pequenos erros de ponto flutuante em área quase nula.
    if area_sq < 0:
        area_sq = 0.0
    area = math.sqrt(area_sq)
    return round(area, 2)
