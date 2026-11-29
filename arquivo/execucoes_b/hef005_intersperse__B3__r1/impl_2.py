from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """ Insert a number 'delimeter' between every two consecutive elements of input list `numbers'
    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    # Estratégia alternativa: construir pares (delimitador, elemento) para cada
    # elemento após o primeiro, e então achatar prefixando o primeiro elemento.
    if not numbers:
        return []

    head, *tail = numbers
    pairs = ([delimeter, x] for x in tail)
    result = [head]
    for pair in pairs:
        result.extend(pair)
    return result
