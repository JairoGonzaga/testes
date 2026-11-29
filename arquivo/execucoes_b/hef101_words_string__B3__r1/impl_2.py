import re


def words_string(s):
    """
    Divide uma string de palavras separadas por vírgulas ou espaços em uma lista de palavras.

    Estratégia alternativa: em vez de substituir separadores e usar str.split,
    extrai diretamente as sequências de caracteres que não são separadores
    usando uma expressão regular.
    """
    # Cada palavra é uma sequência maximal de caracteres que não são vírgula
    # nem espaço em branco. Sequências vazias (ex.: vírgulas consecutivas ou
    # espaços múltiplos) são naturalmente ignoradas pelo findall.
    return re.findall(r"[^,\s]+", s)
