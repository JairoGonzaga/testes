def sort_third(l: list):
    # Estratégia alternativa: extrai os valores nos índices múltiplos de 3,
    # ordena-os e reinsere de volta nas mesmas posições via iteração com enumerate.
    positions = range(0, len(l), 3)
    sorted_values = iter(sorted(l[i] for i in positions))
    result = list(l)
    for i in positions:
        result[i] = next(sorted_values)
    return result
