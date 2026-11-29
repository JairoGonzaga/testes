from typing import List


def all_prefixes(string: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input string
    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    """
    # Estratégia alternativa: em vez de fatiar diretamente a partir de 1..n,
    # acumulamos caracteres um a um e registramos o estado a cada passo.
    result: List[str] = []
    acumulado = ""
    for caractere in string:
        acumulado += caractere
        result.append(acumulado)
    return result
