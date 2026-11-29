def strange_sort_list(lst):
    # Estratégia alternativa: two-pointer sobre a lista ordenada.
    # Alterna entre pegar o menor restante (índice esquerdo) e o maior
    # restante (índice direito), preservando a ordem de consumo.
    ordered = sorted(lst)
    lo, hi = 0, len(ordered) - 1
    result = []
    take_min = True
    while lo <= hi:
        if take_min:
            result.append(ordered[lo])
            lo += 1
        else:
            result.append(ordered[hi])
            hi -= 1
        take_min = not take_min
    return result
