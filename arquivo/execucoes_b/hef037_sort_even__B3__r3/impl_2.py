def sort_even(l: list):
    # Estratégia alternativa: extrair os valores de índice par, ordená-los
    # e reinseri-los via fatiamento estendido (l[0::2]), mantendo os ímpares intactos.
    result = list(l)
    result[0::2] = sorted(l[0::2])
    return result
