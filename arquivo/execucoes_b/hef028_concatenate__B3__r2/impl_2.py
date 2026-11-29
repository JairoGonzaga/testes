from typing import List


def concatenate(strings: List[str]) -> str:
    """Concatenate list of strings into a single string
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b', 'c'])
    'abc'
    """
    # Estratégia alternativa: redução recursiva por divisão e conquista
    def _combine(items: List[str], lo: int, hi: int) -> str:
        if hi - lo == 0:
            return ""
        if hi - lo == 1:
            return items[lo]
        mid = (lo + hi) // 2
        return _combine(items, lo, mid) + _combine(items, mid, hi)

    return _combine(strings, 0, len(strings))
