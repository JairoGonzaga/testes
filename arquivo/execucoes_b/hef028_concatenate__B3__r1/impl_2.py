from typing import List


def concatenate(strings: List[str]) -> str:
    """Concatenate list of strings into a single string.

    Implementação por redução recursiva dividindo a lista ao meio,
    em vez de um laço ou str.join.
    """
    def _reduce(items: List[str]) -> str:
        n = len(items)
        if n == 0:
            return ''
        if n == 1:
            return items[0]
        mid = n // 2
        return _reduce(items[:mid]) + _reduce(items[mid:])

    return _reduce(list(strings))
