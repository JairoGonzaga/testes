def how_many_times(string: str, substring: str) -> int:
    """Conta ocorrências (incluindo sobrepostas) de substring em string.

    Estratégia alternativa: em vez de fatiar a string ou usar str.find em laço,
    varremos cada posição inicial possível e comparamos a janela com o padrão,
    somando as coincidências. Um padrão vazio não é contado (retorna 0).
    """
    n = len(string)
    m = len(substring)
    if m == 0 or m > n:
        return 0
    return sum(
        1
        for start in range(n - m + 1)
        if all(string[start + k] == substring[k] for k in range(m))
    )
