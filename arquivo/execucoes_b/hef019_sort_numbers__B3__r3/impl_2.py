from typing import List


def sort_numbers(numbers: str) -> str:
    """ Input is a space-delimited string of numberals from 'zero' to 'nine'.
    Valid choices are 'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight' and 'nine'.
    Return the string with numbers sorted from smallest to largest
    >>> sort_numbers('three one five')
    'one three five'
    """
    # Estratégia alternativa: em vez de ordenar as palavras diretamente,
    # mapeamos cada palavra para seu valor inteiro, ordenamos os inteiros
    # e, por fim, reconstruímos a string a partir da tabela inversa.
    words_by_value: List[str] = [
        'zero', 'one', 'two', 'three', 'four',
        'five', 'six', 'seven', 'eight', 'nine',
    ]
    value_of = {word: index for index, word in enumerate(words_by_value)}

    tokens = numbers.split()
    values = sorted(value_of[token] for token in tokens)
    return ' '.join(words_by_value[value] for value in values)
