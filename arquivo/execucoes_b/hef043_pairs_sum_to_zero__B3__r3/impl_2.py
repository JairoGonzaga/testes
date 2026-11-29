def pairs_sum_to_zero(l):
    # Estratégia alternativa: contagem de frequências.
    # Um par de elementos distintos (posições diferentes) soma zero se:
    #   - existe um valor x e seu simétrico -x presentes na lista com x != 0, ou
    #   - o valor 0 aparece pelo menos duas vezes (0 + 0 = 0, com posições distintas).
    from collections import Counter

    counts = Counter(l)
    for value, freq in counts.items():
        if value == 0:
            if freq >= 2:
                return True
        else:
            if -value in counts:
                return True
    return False
