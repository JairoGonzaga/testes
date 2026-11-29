from functools import reduce
from typing import List, Tuple


def sum_product(numbers: List[int]) -> Tuple[int, int]:
    """For a given list of integers, return a tuple consisting of a sum and a product of all the integers in a list.
    Empty sum should be equal to 0 and empty product should be equal to 1.
    """
    # Estratégia alternativa: a soma é obtida por redução com identidade 0 e
    # o produto por redução com identidade 1, ambos com valores iniciais
    # explícitos para que listas vazias produzam (0, 1).
    total = reduce(lambda acc, x: acc + x, numbers, 0)
    prod = reduce(lambda acc, x: acc * x, numbers, 1)
    return (total, prod)
