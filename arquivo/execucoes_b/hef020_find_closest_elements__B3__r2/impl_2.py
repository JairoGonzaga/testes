from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    # Estratégia alternativa: ordenar os valores com índice original e
    # comparar apenas pares adjacentes na ordem crescente. Em uma lista
    # ordenada, o par de menor diferença absoluta é sempre formado por
    # vizinhos adjacentes, então basta uma varredura linear.
    indexed = sorted(enumerate(numbers), key=lambda pair: (pair[1], pair[0]))

    best_pair = None
    best_gap = None
    for k in range(len(indexed) - 1):
        lo = indexed[k][1]
        hi = indexed[k + 1][1]
        gap = hi - lo
        if best_gap is None or gap < best_gap:
            best_gap = gap
            best_pair = (lo, hi)

    return (float(best_pair[0]), float(best_pair[1]))
