def remove_vowels(text):
    # Abordagem alternativa: filtragem por conjunto de caracteres removidos,
    # usando str.translate com uma tabela construída a partir das vogais
    # (minúsculas e maiúsculas). Caracteres não vogais, incluindo quebras de
    # linha, são preservados.
    vowels = "aeiouAEIOU"
    table = {ord(v): None for v in vowels}
    return text.translate(table)
