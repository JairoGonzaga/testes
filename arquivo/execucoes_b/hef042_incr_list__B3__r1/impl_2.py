def incr_list(l: list):
    # Estratégia alternativa: mapear cada elemento via índice, construindo
    # a nova lista a partir de um gerador que aplica um incremento unitário
    # por meio de uma função auxiliar.
    def _add_one(x):
        return x + 1

    return list(map(_add_one, l))
