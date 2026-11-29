from typing import List


def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """ Filter an input list of strings only for ones that contain given substring
    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    def _matches(s: str) -> bool:
        # Verifica ocorrência do substring por deslocamento manual
        n, m = len(s), len(substring)
        if m == 0:
            return True
        return any(s[i:i + m] == substring for i in range(n - m + 1))

    return [s for s in strings if _matches(s)]
