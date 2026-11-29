def incr_list(l: list):
    # Estratégia alternativa: construção por mapeamento de índices com map e
    # uma função auxiliar de incremento, sem usar list comprehension.
    def _inc(x):
        return x + 1

    return list(map(_inc, l))
