def pairs_sum_to_zero(l):
    # Estratégia alternativa: contagem de frequência com Counter-like dict.
    # Dois elementos distintos (por posição) somam zero se:
    #   - existe x e -x com x != 0 e ambos presentes; ou
    #   - 0 aparece pelo menos duas vezes (dois zeros distintos somam zero).
    freq = {}
    for x in l:
        freq[x] = freq.get(x, 0) + 1

    for x, c in freq.items():
        if x == 0:
            if c >= 2:
                return True
        elif -x in freq:
            return True
    return False
