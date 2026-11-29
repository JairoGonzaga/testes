def sort_third(l: list):
    # Estratégia alternativa: coletar os valores nos índices múltiplos de 3,
    # ordená-los e reinseri-los, usando uma cópia da lista original.
    result = list(l)
    positions = range(0, len(l), 3)
    sorted_values = sorted(l[i] for i in positions)
    for i, value in zip(positions, sorted_values):
        result[i] = value
    return result
