from typing import List


def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """ Filter an input list of strings only for ones that contain given substring
    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    def _keep(s: str) -> bool:
        # Verifica a presença do substring via deslizamento de janela de mesmo tamanho,
        # em vez de usar o operador `in` diretamente.
        n, m = len(s), len(substring)
        if m == 0:
            return True
        return any(s[i:i + m] == substring for i in range(n - m + 1))

    return list(filter(_keep, strings))
