def right_angle_triangle(a, b, c):
    # Estratégia alternativa: ordenar os lados e verificar a relação de Pitágoras
    # com a hipotenusa sendo o maior lado. Usa a estratégia de comparação de
    # quadrados em vez de procurar explicitamente o ângulo reto.
    sides = sorted([a, b, c])
    x, y, z = sides
    if x <= 0:
        return False
    return x * x + y * y == z * z
