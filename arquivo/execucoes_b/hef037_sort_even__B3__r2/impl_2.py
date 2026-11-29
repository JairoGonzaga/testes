def sort_even(l: list):
    # Estratégia alternativa: extrair os valores de índice par, ordená-los
    # e reinserir por fatiamento estendido (slice assignment), sem reconstruir
    # a lista do zero com um loop indexado.
    result = list(l)
    even_values = sorted(result[0::2])
    result[0::2] = even_values
    return result
