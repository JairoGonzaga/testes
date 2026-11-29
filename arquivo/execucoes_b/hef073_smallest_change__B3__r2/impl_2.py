def smallest_change(arr):
    # Estratégia alternativa: contar pares de posições espelhadas via
    # zip sobre a lista e sua reversa, em vez de índices i/j manuais.
    # Cada par (x, y) com x != y exige exatamente uma troca.
    return sum(1 for x, y in zip(arr, reversed(arr)) if x != y) // 2
