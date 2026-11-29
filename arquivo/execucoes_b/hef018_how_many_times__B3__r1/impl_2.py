def how_many_times(string: str, substring: str) -> int:
    """Conta ocorrências sobrepostas de `substring` em `string`.

    Estratégia alternativa: em vez de fatiar a string ou usar str.find em loop,
    percorremos cada posição inicial possível e verificamos com str.startswith
    se a substring começa ali. Isso naturalmente conta sobreposições.
    """
    n = len(string)
    m = len(substring)
    if m == 0 or m > n:
        return 0
    return sum(1 for i in range(n - m + 1) if string.startswith(substring, i))
