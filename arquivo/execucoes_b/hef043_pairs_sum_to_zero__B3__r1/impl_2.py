def pairs_sum_to_zero(l):
    # Estratégia alternativa: contagem de frequências com Counter-like dict.
    # Um par de elementos distintos (posições diferentes) soma zero se:
    #   - existe x e -x com x != 0 e ambos presentes na lista, OU
    #   - o valor 0 aparece pelo menos duas vezes (0 + 0 = 0, posições distintas).
    counts = {}
    for x in l:
        counts[x] = counts.get(x, 0) + 1

    for x, c in counts.items():
        if x == 0:
            if c >= 2:
                return True
        elif -x in counts:
            return True
    return False
