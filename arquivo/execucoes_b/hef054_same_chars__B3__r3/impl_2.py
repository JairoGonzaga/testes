def same_chars(s0: str, s1: str):
    # Estratégia alternativa: comparar os conjuntos de caracteres distintos
    # de cada palavra (em vez de contar ocorrências ou ordenar).
    return set(s0) == set(s1)
