from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """ Insert a number 'delimeter' between every two consecutive elements of input list `numbers'
    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    # Exemplos resolvidos à mão:
    # intersperse([], 4)        -> sem elementos, sem separadores -> []
    # intersperse([1, 2, 3], 4) -> 1, 4, 2, 4, 3 (separador entre cada par consecutivo)
    # intersperse([7], 0)       -> um único elemento, nenhum par -> [7]

    result: List[int] = []
    for i, value in enumerate(numbers):
        if i > 0:
            result.append(delimeter)
        result.append(value)
    return result
