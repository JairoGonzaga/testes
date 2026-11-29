import re


def words_string(s):
    """
    Divide uma string de palavras separadas por vírgulas ou espaços
    e retorna uma lista com as palavras.

    Estratégia: em vez de split/replace, extrai todas as sequências de
    caracteres que não sejam vírgula nem espaço em branco usando expressão
    regular. Isso ignora separadores repetidos e espaços nas extremidades.
    """
    return re.findall(r"[^,\s]+", s)
