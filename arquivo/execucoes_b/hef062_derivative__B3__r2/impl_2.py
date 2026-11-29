def derivative(xs: list):
    # Estratégia alternativa: enumerar pares (índice, coeficiente) e aplicar
    # a regra da potência sobre os termos de grau >= 1 via zip com range.
    # d/dx (c_k * x^k) = k * c_k * x^(k-1)
    if len(xs) <= 1:
        return []
    return [k * c for k, c in zip(range(1, len(xs)), xs[1:])]
