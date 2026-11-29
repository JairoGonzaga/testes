from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """ Insert a number 'delimeter' between every two consecutive elements of input list `numbers'
    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    # Estratégia alternativa: construir pares (elemento, delimitador) e
    # remover o delimitador do final, em vez de verificar índices a cada passo.
    if not numbers:
        return []
    pairs = [x for n in numbers for x in (n, delimeter)]
    # Remove o último delimitador adicionado, que não deve existir.
    return pairs[:-1]
