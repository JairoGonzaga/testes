def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    # Estratégia alternativa: mapear cada caractere pelo seu par de caixa
    # usando str.swapcase implementado manualmente via ord/chr para ASCII,
    # delegando ao método padrão apenas para caracteres não-ASCII.
    def _flip_char(ch: str) -> str:
        if 'a' <= ch <= 'z':
            return chr(ord(ch) - 32)
        if 'A' <= ch <= 'Z':
            return chr(ord(ch) + 32)
        return ch

    return ''.join(_flip_char(ch) if ord(ch) < 128 else ch.swapcase() for ch in string)
