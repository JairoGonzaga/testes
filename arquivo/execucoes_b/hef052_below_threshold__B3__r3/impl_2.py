def below_threshold(l: list, t: int):
    # Estratégia alternativa: redução com all() sobre um gerador de comparações,
    # sem usar um laço explícito nem comparação direta de máximo.
    return all(map(lambda x: x < t, l))
