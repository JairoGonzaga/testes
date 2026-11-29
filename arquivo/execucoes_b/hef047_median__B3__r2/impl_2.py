def median(l: list):
    """Return median of elements in the list l.
    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    15.0
    """
    # Estratégia alternativa: em vez de ordenar a lista inteira,
    # usamos um contador de frequências (contagem por valor) e
    # percorremos os valores em ordem crescente até atingir a posição
    # do(s) elemento(s) central(is).
    from collections import Counter

    n = len(l)
    counts = Counter(l)

    def kth_smallest_positions(k):
        # Retorna o k-ésimo menor elemento (0-indexado) usando as contagens.
        acumulado = 0
        for valor in sorted(counts):
            acumulado += counts[valor]
            if acumulado > k:
                return valor
        raise ValueError("posição fora do intervalo")

    meio = n // 2
    if n % 2 == 1:
        return kth_smallest_positions(meio)
    menor = kth_smallest_positions(meio - 1)
    maior = kth_smallest_positions(meio)
    return (menor + maior) / 2
