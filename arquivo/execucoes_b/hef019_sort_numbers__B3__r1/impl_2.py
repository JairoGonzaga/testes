from typing import List


def sort_numbers(numbers: str) -> str:
    """ Input is a space-delimited string of numberals from 'zero' to 'nine'.
    Valid choices are 'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight' and 'nine'.
    Return the string with numbers sorted from smallest to largest
    >>> sort_numbers('three one five')
    'one three five'
    """
    # Estratégia alternativa: em vez de ordenar as palavras diretamente,
    # mapeamos cada palavra para seu índice numérico (0-9), agrupamos as
    # contagens por dígito (counting sort) e reconstruímos a string.
    names: List[str] = [
        'zero', 'one', 'two', 'three', 'four',
        'five', 'six', 'seven', 'eight', 'nine',
    ]
    index = {name: i for i, name in enumerate(names)}

    tokens = numbers.split()
    counts = [0] * len(names)
    for token in tokens:
        counts[index[token]] += 1

    result: List[str] = []
    for digit, count in enumerate(counts):
        result.extend([names[digit]] * count)

    return ' '.join(result)
