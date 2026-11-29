from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    # Estratégia alternativa: ordenar os valores e comparar apenas pares adjacentes.
    # Após a ordenação, o par de menor distância sempre é formado por vizinhos consecutivos.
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

    smaller, larger = best_pair
    return (smaller, larger)
