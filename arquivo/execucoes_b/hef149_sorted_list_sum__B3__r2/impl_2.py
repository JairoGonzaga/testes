def sorted_list_sum(lst):
    # Estratégia alternativa: primeiro ordenar tudo pela chave (tamanho, valor)
    # e depois filtrar os de tamanho ímpar, em vez de filtrar antes de ordenar.
    ordenados = sorted(lst, key=lambda s: (len(s), s))
    return [s for s in ordenados if len(s) % 2 == 0]
