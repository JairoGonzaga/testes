def max_element(l: list):
    """Return maximum element in the list.
    >>> max_element([1, 2, 3])
    3
    >>> max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    123
    """
    # Estratégia alternativa: redução com functools.reduce em vez de iteração direta
    from functools import reduce

    def _pick_larger(a, b):
        return a if a >= b else b

    return reduce(_pick_larger, l)
