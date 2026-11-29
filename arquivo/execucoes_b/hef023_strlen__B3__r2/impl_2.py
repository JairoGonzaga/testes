def strlen(string: str) -> int:
    """Return length of given string
    >>> strlen('')
    0
    >>> strlen('abc')
    3
    """
    # Estratégia alternativa: contar caracteres por iteração de índices
    # via enumerate sobre um iterador, em vez de usar len() diretamente.
    count = 0
    for _ in enumerate(string):
        count += 1
    return count
