from typing import List


def concatenate(strings: List[str]) -> str:
    """Concatenate list of strings into a single string
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b', 'c'])
    'abc'
    """
    # Estratégia alternativa: redução recursiva por divisão ao meio,
    # em vez de str.join ou de um laço acumulador.
    def _reduce(items: List[str], lo: int, hi: int) -> str:
        if hi - lo == 0:
            return ""
        if hi - lo == 1:
            return items[lo]
        mid = (lo + hi) // 2
        return _reduce(items, lo, mid) + _reduce(items, mid, hi)

    return _reduce(strings, 0, len(strings))
