def max_element(l: list):
    """Return maximum element in the list.
    >>> max_element([1, 2, 3])
    3
    >>> max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    123
    """
    # Estratégia alternativa: redução por pares (divisão e conquista)
    # em vez de iterar linearmente com um acumulador.
    def _reduce(items, start, end):
        if end - start == 1:
            return items[start]
        mid = (start + end) // 2
        left = _reduce(items, start, mid)
        right = _reduce(items, mid, end)
        return left if left >= right else right

    return _reduce(l, 0, len(l))
