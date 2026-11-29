from typing import List


def all_prefixes(string: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input string
    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    """
    # Estratégia alternativa: gera os índices de fim com range e fatia
    # a string a partir do início, em vez de acumular caracteres num loop.
    return [string[:end] for end in range(1, len(string) + 1)]
