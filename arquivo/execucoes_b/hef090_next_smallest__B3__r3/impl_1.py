def next_smallest(lst):
    """
    Retorna o 2º menor elemento distinto da lista de inteiros.
    Retorna None se não existir tal elemento.
    """
    unique_sorted = sorted(set(lst))
    if len(unique_sorted) < 2:
        return None
    return unique_sorted[1]
