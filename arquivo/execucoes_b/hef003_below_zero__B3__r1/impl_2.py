from typing import List
from itertools import accumulate


def below_zero(operations: List[int]) -> bool:
    """ You're given a list of deposit and withdrawal operations on a bank account that starts with
    zero balance. Your task is to detect if at any point the balance of account fallls below zero, and
    at that point function should return True. Otherwise it should return False.
    >>> below_zero([1, 2, 3])
    False
    >>> below_zero([1, 2, -4, 5])
    True
    """
    # Estratégia alternativa: calcula os saldos parciais com accumulate
    # e verifica se algum deles é negativo (via any, sem loop explícito).
    return any(balance < 0 for balance in accumulate(operations, initial=0))
