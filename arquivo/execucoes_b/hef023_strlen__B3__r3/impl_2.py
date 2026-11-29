def strlen(string: str) -> int:
    """Return length of given string
    >>> strlen('')
    0
    >>> strlen('abc')
    3
    """
    # Estratégia alternativa: contagem via iteração acumulativa
    # em vez de usar len() diretamente.
    count = 0
    for _ in string:
        count += 1
    return count
