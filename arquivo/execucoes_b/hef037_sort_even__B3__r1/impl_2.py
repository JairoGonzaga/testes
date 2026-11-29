def sort_even(l: list):
    # Estratégia alternativa: extrai os valores das posições pares, ordena,
    # e reinsere usando um iterador sobre os valores ordenados.
    even_values = iter(sorted(l[::2]))
    return [next(even_values) if i % 2 == 0 else v for i, v in enumerate(l)]
