import pytest

from alvo import remove_vowels


# R1 — Remove vogais (a, e, i, o, u, em maiúsculas e minúsculas) e preserva o restante do texto.

def test_r1_empty_string_returns_empty_string():
    # Valor-limite: entrada vazia
    assert remove_vowels('') == ''


def test_r1_newline_is_preserved_and_vowels_removed():
    # Quebra de linha deve ser mantida; vogais removidas de ambos os lados
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_removes_lowercase_vowels():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_of_only_vowels_returns_empty_string():
    # Valor-limite: todas as caracteres são vogais
    assert remove_vowels('aaaaa') == ''


def test_r1_removes_uppercase_and_lowercase_vowels_keeping_consonants():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_string_without_vowels_is_unchanged():
    # Valor-limite: nenhuma vogal presente
    assert remove_vowels('zbcd') == 'zbcd'
