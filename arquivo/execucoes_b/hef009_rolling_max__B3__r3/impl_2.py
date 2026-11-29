from typing import List


def rolling_max(numbers: List[int]) -> List[int]:
    """From a given list of integers, generate a list of rolling maximum element
    found until given moment in the sequence.
    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]
    """
    # Estratégia alternativa: usar itertools.accumulate com max como
    # função binária, em vez de manter um laço explícito com variável de estado.
    from itertools import accumulate

    return list(accumulate(numbers, max))
