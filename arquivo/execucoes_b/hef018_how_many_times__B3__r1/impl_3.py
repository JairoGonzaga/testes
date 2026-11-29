def how_many_times(string: str, substring: str) -> int:
    """ Find how many times a given substring can be found in the original string. Count overlaping cases.
    >>> how_many_times('', 'a')
    0
    >>> how_many_times('aaa', 'a')
    3
    >>> how_many_times('aaaa', 'aa')
    3
    """
    # Resolução manual de exemplos:
    # 1) string='', substring='a'  -> não há posições possíveis -> 0
    # 2) string='aaa', substring='a' -> posições 0,1,2 casam -> 3
    # 3) string='aaaa', substring='aa' -> posições 0,1,2 casam (sobreposição) -> 3
    # 4) string='abab', substring='ab' -> posições 0 e 2 casam -> 2
    #
    # Estratégia: varrer todas as posições iniciais i de 0 até len(string)-len(substring)
    # inclusive, contando as que correspondem à substring (sobreposição permitida).
    if len(substring) == 0:
        return 0
    count = 0
    for i in range(len(string) - len(substring) + 1):
        if string[i:i + len(substring)] == substring:
            count += 1
    return count
