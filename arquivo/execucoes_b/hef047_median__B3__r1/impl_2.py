def median(l: list):
    """Return median of elements in the list l.
    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    15.0
    """
    # Estratégia alternativa: em vez de ordenar a lista inteira,
    # usamos contagem de posições via "selecionar o k-ésimo menor"
    # por comparação de pares (ordenação por contagem de inversões).
    n = len(l)

    def rank(x):
        # posição de x na ordenação: quantos elementos são menores
        return sum(1 for y in l if y < x)

    def kth_smallest_by_rank(k):
        # encontra o elemento cujo rank (com desempate por índice) é k
        for i, x in enumerate(l):
            r = rank(x)
            # desempate: elementos iguais recebem rank por ordem de aparição
            r += sum(1 for j in range(i) if l[j] == x)
            if r == k:
                return x
        raise ValueError("k fora do intervalo")

    if n % 2 == 1:
        return kth_smallest_by_rank(n // 2)
    lo = kth_smallest_by_rank(n // 2 - 1)
    hi = kth_smallest_by_rank(n // 2)
    return (lo + hi) / 2
