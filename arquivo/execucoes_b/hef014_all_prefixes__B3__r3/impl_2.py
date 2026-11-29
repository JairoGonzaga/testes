from typing import List


def all_prefixes(string: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input string
    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    """
    # Estratégia alternativa: construir os prefixos acumulando caracteres
    # via redução (sem fatiamento direto de string[:i]).
    def _accumulate(chars: str) -> List[str]:
        result: List[str] = []
        acc = ""
        for ch in chars:
            acc = acc + ch
            result.append(acc)
        return result

    return _accumulate(string)
