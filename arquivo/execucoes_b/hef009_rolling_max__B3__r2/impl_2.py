from typing import List


def rolling_max(numbers: List[int]) -> List[int]:
    """From a given list of integers, generate a list of rolling maximum element found until given moment
    in the sequence.
    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]
    """
    # Estratégia alternativa: redução com functools.accumulate sobre pares (índice, valor),
    # em vez de um laço explícito mantendo o máximo corrente.
    from functools import accumulate

    if not numbers:
        return []
    return list(accumulate(numbers, lambda acc, x: x if x > acc else acc))
