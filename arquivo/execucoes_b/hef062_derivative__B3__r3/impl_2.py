def derivative(xs: list):
    # Abordagem alternativa: usar zip para pareres (coeficiente, expoente)
    # e construir o resultado a partir do índice 1 em diante.
    # Para cada termo a_k * x^k (k >= 1), a derivada é k * a_k * x^(k-1).
    if len(xs) <= 1:
        return []
    return [coef * exp for exp, coef in enumerate(xs) if exp > 0]
