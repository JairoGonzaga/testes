from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """ Insert a number 'delimeter' between every two consecutive elements of input list `numbers'
    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    # Estratégia alternativa: construir pares (delimitador, elemento) para cada
    # elemento após o primeiro, e depois achatar com o primeiro elemento na frente.
    if not numbers:
        return []

    def _pairs(seq: List[int]):
        # Gera (delimeter, x) para cada x a partir do segundo elemento.
        for idx in range(1, len(seq)):
            yield delimeter
            yield seq[idx]

    return [numbers[0]] + list(_pairs(numbers))
