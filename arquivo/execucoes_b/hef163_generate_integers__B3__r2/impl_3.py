def generate_integers(a, b):
    # Exemplos resolvidos à mão:
    # 1) a=2, b=8: intervalo [2..8] -> pares: 2,4,6,8 -> [2, 4, 6, 8]
    # 2) a=8, b=2: ordem invertida, intervalo [2..8] -> [2, 4, 6, 8]
    # 3) a=10, b=14: intervalo [10..14] -> dígitos pares de 0 a 9 não aparecem -> []
    #
    # Interpretação: "dígitos pares" são os valores 0, 2, 4, 6, 8 no intervalo.
    # Como o intervalo está limitado a dígitos (0-9), basta considerar os valores
    # pares do intervalo que também são dígitos de um só algarismo.
    low, high = min(a, b), max(a, b)
    return [n for n in range(low, high + 1) if n % 2 == 0 and 0 <= n <= 9]
