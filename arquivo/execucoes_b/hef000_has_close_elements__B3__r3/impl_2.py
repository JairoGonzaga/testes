from typing import List


def has_close_elements(numbers: List[float], threshold: float) -> bool:
    """ Check if in given list of numbers, are any two numbers closer to each other than
    given threshold.
    >>> has_close_elements([1.0, 2.0, 3.0], 0.5)
    False
    >>> has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    True
    """
    # Estratégia alternativa: ordenar a lista e comparar apenas vizinhos adjacentes.
    # Após a ordenação, se existir algum par com diferença < threshold,
    # ele necessariamente aparece como par de vizinhos consecutivos.
    ordered = sorted(numbers)
    for previous, current in zip(ordered, ordered[1:]):
        if current - previous < threshold:
            return True
    return False
