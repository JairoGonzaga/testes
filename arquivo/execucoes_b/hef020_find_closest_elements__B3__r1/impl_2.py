from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    # Estratégia alternativa: ordena os valores com índices originais e
    # varre apenas pares adjacentes na ordem crescente. Para cada par
    # adjacente a diferença é a menor possível entre quaisquer dois
    # elementos distintos por posição, então basta comparar essas diferenças.
    indexed = sorted(enumerate(numbers), key=lambda pair: pair[1])

    best_gap = None
    best_pair = None
    for position in range(len(indexed) - 1):
        _, low = indexed[position]
        _, high = indexed[position + 1]
        gap = high - low
        if best_gap is None or gap < best_gap:
            best_gap = gap
            best_pair = (low, high)

    return (float(best_pair[0]), float(best_pair[1]))
