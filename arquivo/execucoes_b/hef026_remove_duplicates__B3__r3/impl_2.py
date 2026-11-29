from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    """ From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.
    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    # Estratégia alternativa: contar ocorrências com dicionário e, em seguida,
    # filtrar a lista original mantendo apenas os valores de contagem igual a 1.
    counts: dict = {}
    for value in numbers:
        counts[value] = counts.get(value, 0) + 1
    return [value for value in numbers if counts[value] == 1]
