from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    # Exemplo 1 (à mão): [1.0, 2.0, 3.0, 4.0, 5.0, 2.2]
    #   Pares com menor diferença: (2.0, 2.2) com diferença 0.2 -> (2.0, 2.2)
    # Exemplo 2 (à mão): [1.0, 2.0, 3.0, 4.0, 5.0, 2.0]
    #   Par (2.0, 2.0) com diferença 0.0 -> (2.0, 2.0)
    # Exemplo 3 (à mão): [10.0, 1.0, 5.0]
    #   Diferenças: |10-1|=9, |10-5|=5, |1-5|=4 -> (1.0, 5.0)

    best_pair = None
    best_diff = None
    n = len(numbers)
    for i in range(n):
        for j in range(i + 1, n):
            a, b = numbers[i], numbers[j]
            diff = abs(a - b)
            if best_diff is None or diff < best_diff:
                best_diff = diff
                best_pair = (min(a, b), max(a, b))
    return best_pair
