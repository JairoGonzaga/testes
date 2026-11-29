def below_threshold(l: list, t: int):
    # Estratégia alternativa: redução com all() sobre um gerador de comparações,
    # em vez de um laço explícito com return antecipado.
    return all(map(lambda x: x < t, l))
