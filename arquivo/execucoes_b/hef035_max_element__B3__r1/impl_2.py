def max_element(l: list):
    """Return maximum element in the list.
    >>> max_element([1, 2, 3])
    3
    >>> max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    123
    """
    # Estratégia alternativa: redução com functools.reduce em vez de um laço explícito
    from functools import reduce

    return reduce(lambda acc, x: x if x > acc else acc, l)
