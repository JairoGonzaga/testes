from typing import List


def sort_numbers(numbers: str) -> str:
    """ Input is a space-delimited string of numberals from 'zero' to 'nine'.
    Valid choices are 'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight' and 'nine'.
    Return the string with numbers sorted from smallest to largest
    >>> sort_numbers('three one five')
    'one three five'
    """
    # Estratégia alternativa: em vez de ordenar as palavras diretamente,
    # mapeamos cada palavra para o seu índice numérico (0-9), agrupamos
    # as palavras por índice (balde/counting sort) e reconstruímos a string.
    words_in_order: List[str] = [
        'zero', 'one', 'two', 'three', 'four',
        'five', 'six', 'seven', 'eight', 'nine',
    ]
    rank = {word: idx for idx, word in enumerate(words_in_order)}

    buckets: List[List[str]] = [[] for _ in words_in_order]
    for token in numbers.split():
        buckets[rank[token]].append(token)

    result: List[str] = []
    for bucket in buckets:
        result.extend(bucket)
    return ' '.join(result)
