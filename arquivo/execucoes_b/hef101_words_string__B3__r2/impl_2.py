import re


def words_string(s):
    """
    Divide uma string de palavras separadas por vírgulas e/ou espaços
    em uma lista de palavras, usando uma expressão regular que casa
    sequências de caracteres que não sejam vírgula nem espaço em branco.
    """
    return re.findall(r"[^,\s]+", s)
