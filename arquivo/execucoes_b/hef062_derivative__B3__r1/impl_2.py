def derivative(xs: list):
    # Estratégia alternativa: enumerate sobre a cauda (xs[1:]) e multiplicar
    # cada coeficiente pelo seu índice de potência (começando em 1).
    # Equivalente a: [i * c for i, c in enumerate(xs)][1:]
    return [k * c for k, c in enumerate(xs[1:], start=1)]
