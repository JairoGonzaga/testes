def sorted_list_sum(lst):
    # Estratégia alternativa: primeiro ordena tudo por (comprimento, ordem alfabética),
    # depois filtra os de comprimento par usando uma comprensão de mapeamento por pares.
    # Mantém duplicatas e não altera a lista original.
    ordenada = sorted(lst, key=lambda s: (len(s), s))
    return [s for s in ordenada if len(s) % 2 == 0]
