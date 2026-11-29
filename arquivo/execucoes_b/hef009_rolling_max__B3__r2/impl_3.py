from typing import List


def rolling_max(numbers: List[int]) -> List[int]:
    """From a given list of integers, generate a list of rolling maximum element
    found until given moment in the sequence.
    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]
    """
    # Exemplos resolvidos à mão:
    # [1, 2, 3, 2, 3, 4, 2] -> prefixos máximos: 1, max(1,2)=2, max(..,3)=3,
    #   max(..,2)=3, max(..,3)=3, max(..,4)=4, max(..,2)=4  => [1, 2, 3, 3, 3, 4, 4]
    # [5, 1, 0] -> 5, 5, 5  => [5, 5, 5]
    # [] -> []
    result: List[int] = []
    current = None
    for value in numbers:
        if current is None or value > current:
            current = value
        result.append(current)
    return result
