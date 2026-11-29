def right_angle_triangle(a, b, c):
    # Estratégia alternativa: ordenar os lados e verificar o teorema de Pitágoras
    # via comparação de quadrados, sem identificar explicitamente a hipotenusa
    # pela posição original.
    lados = sorted((a, b, c))
    if any(lado <= 0 for lado in lados):
        return False
    x, y, z = (lado * lado for lado in lados)
    return x + y == z
