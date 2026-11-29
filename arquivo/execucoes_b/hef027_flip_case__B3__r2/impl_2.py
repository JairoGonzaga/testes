def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    # Estratégia alternativa: troca de caso via tradução de tabela de caracteres
    # construída a partir do alfabeto ASCII, em vez de str.swapcase().
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    table = str.maketrans(lower + upper, upper + lower)
    return string.translate(table)
