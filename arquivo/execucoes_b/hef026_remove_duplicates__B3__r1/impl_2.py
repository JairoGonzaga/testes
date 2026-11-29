from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    """ From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.
    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    # Estratégia alternativa: contar ocorrências com dicionário e, em seguida,
    # filtrar a lista original preservando a ordem. Elementos cuja contagem
    # é exatamente 1 são mantidos; os demais (contagem > 1) são removidos.
    counts = {}
    for n in numbers:
        counts[n] = counts.get(n, 0) + 1
    return [n for n in numbers if counts[n] == 1]
