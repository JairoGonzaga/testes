def triples_sum_to_zero(l: list):
    """
    Retorna True se existirem três elementos distintos (por índice) na lista
    cuja soma seja zero, e False caso contrário.
    """
    n = len(l)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if l[i] + l[j] + l[k] == 0:
                    return True
    return False
