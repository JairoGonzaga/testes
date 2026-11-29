import math


def triangle_area(a, b, c):
    # Estratégia alternativa: validação por ordenação dos lados.
    # Ordenando os lados, a condição "soma de quaisquer dois > terceiro"
    # reduz-se a verificar apenas que a soma dos dois menores é maior que o maior.
    x, y, z = sorted((a, b, c))
    if not (x + y > z):
        return -1

    # Área via fórmula de Heron, usando o semiperímetro.
    s = (a + b + c) / 2.0
    area_sq = s * (s - a) * (s - b) * (s - c)
    # Protege contra pequenas imprecisões de ponto flutuante.
    if area_sq < 0:
        area_sq = 0.0
    return round(math.sqrt(area_sq), 2)
