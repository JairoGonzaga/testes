def right_angle_triangle(a, b, c):
    # Estratégia alternativa: ordenar os lados e verificar a relação de Pitágoras
    # com a hipotenusa sendo o maior lado. Uma terna (x, y, z) com x <= y <= z
    # forma triângulo retângulo quando x² + y² == z².
    sides = sorted((a, b, c))
    x, y, z = sides

    # Lados não positivos não formam um triângulo válido
    if x <= 0:
        return False

    # Desigualdade triangular: a soma dos dois menores deve superar o maior
    if x + y <= z:
        return False

    # Verificação de Pitágoras com comparação exata
    return x * x + y * y == z * z
