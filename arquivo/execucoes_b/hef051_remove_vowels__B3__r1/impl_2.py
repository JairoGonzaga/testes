def remove_vowels(text):
    # Estratégia diferente: remoção por tradução de tabela de caracteres
    # em vez de iterar caractere a caractere com um filtro explícito.
    # Vogais consideradas: a, e, i, o, u em maiúsculas e minúsculas.
    # Maiúsculas como 'A' também são removidas (ver regra 'aaBAA' -> 'B').
    _table = str.maketrans('', '', 'aeiouAEIOU')
    return text.translate(_table)
