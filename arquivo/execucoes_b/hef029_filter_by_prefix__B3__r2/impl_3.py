from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    >>> filter_by_prefix([], 'a')
    []
    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    # Exemplo 1: strings=[], prefix='a'  -> nenhuma string, resultado []
    # Exemplo 2: strings=['abc','bcd','cde','array'], prefix='a'
    #            'abc' começa com 'a' -> sim; 'bcd' -> não; 'cde' -> não; 'array' -> sim
    #            resultado ['abc','array']
    # Exemplo 3: strings=['abc','ab'], prefix='abc' -> só 'abc' começa com 'abc'
    #            resultado ['abc']
    return [s for s in strings if s.startswith(prefix)]
