def strlen(string: str) -> int:
    """Return length of given string
    >>> strlen('')
    0
    >>> strlen('abc')
    3
    """
    # Estratégia alternativa: contar caracteres via iteração acumulando
    # um contador a partir de uma enumeração, em vez de usar len().
    count = 0
    for _ in string:
        count += 1
    return count
