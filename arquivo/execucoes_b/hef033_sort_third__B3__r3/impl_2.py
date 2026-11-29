def sort_third(l: list):
    # Estratégia diferente: coletar os valores nos índices múltiplos de 3,
    # ordená-los e reinseri-los, usando uma cópia da lista original.
    result = list(l)
    indices = range(0, len(l), 3)
    sorted_values = sorted(l[i] for i in indices)
    for i, value in zip(indices, sorted_values):
        result[i] = value
    return result
