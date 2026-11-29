def incr_list(l: list):
    # Estratégia alternativa: construir o resultado via índices e aritmética
    # de mapeamento, em vez de list comprehension direta.
    def _inc(x):
        return x + 1

    resultado = []
    for i in range(len(l)):
        resultado.append(_inc(l[i]))
    return resultado
