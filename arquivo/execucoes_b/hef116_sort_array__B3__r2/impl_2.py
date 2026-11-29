def _count_ones(n):
    """Conta os bits 1 da representação binária do valor absoluto de n."""
    n = abs(n)
    total = 0
    while n:
        total += n & 1
        n >>= 1
    return total


def sort_array(arr):
    """
    Ordena por número de uns na representação binária (crescente) e,
    em caso de empate, pelo valor decimal (crescente).
    Retorna sempre uma lista.
    """
    # Primeira passagem: ordenação por valor decimal
    by_value = sorted(list(arr))
    # Segunda passagem: ordenação estável pela contagem de uns
    return sorted(by_value, key=_count_ones)
