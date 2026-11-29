from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    # Exemplos resolvidos à mão:
    # [1.0, 2.0, 3.0, 4.0, 5.0, 2.2]
    #   Ordenado: [1.0, 2.0, 2.2, 3.0, 4.0, 5.0]
    #   Diferenças adjacentes: 1.0, 0.2, 0.8, 1.0, 1.0 -> menor 0.2 em (2.0, 2.2)
    #   Resultado esperado: (2.0, 2.2)
    #
    # [1.0, 2.0, 3.0, 4.0, 5.0, 2.0]
    #   Ordenado: [1.0, 2.0, 2.0, 3.0, 4.0, 5.0]
    #   Diferenças adjacentes: 1.0, 0.0, 1.0, 1.0, 1.0 -> menor 0.0 em (2.0, 2.0)
    #   Resultado esperado: (2.0, 2.0)
    #
    # [10.0, -3.0, 7.5]
    #   Ordenado: [-3.0, 7.5, 10.0]
    #   Diferenças: 10.5, 2.5 -> menor em (7.5, 10.0)
    #   Resultado esperado: (7.5, 10.0)

    ordered = sorted(numbers)
    best_pair = (ordered[0], ordered[1])
    best_diff = ordered[1] - ordered[0]
    for i in range(1, len(ordered) - 1):
        diff = ordered[i + 1] - ordered[i]
        if diff < best_diff:
            best_diff = diff
            best_pair = (ordered[i], ordered[i + 1])
    return best_pair
