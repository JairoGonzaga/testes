import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo (docstring HumanEval)


def test_r1_string_vazia_e_palindromo():
    assert is_palindrome('') is True


def test_r1_palindromo_de_tres_caracteres():
    assert is_palindrome('aba') is True


def test_r1_todos_caracteres_iguais_e_palindromo():
    assert is_palindrome('aaaaa') is True


def test_r1_nao_palindromo_retorna_false():
    assert is_palindrome('zbcd') is False


def test_r1_valor_limite_um_caractere_e_palindromo():
    assert is_palindrome('a') is True


def test_r1_valor_limite_dois_caracteres_iguais():
    assert is_palindrome('aa') is True


def test_r1_valor_limite_dois_caracteres_diferentes():
    assert is_palindrome('ab') is False


def test_r1_palindromo_de_comprimento_par():
    assert is_palindrome('abba') is True


def test_r1_quase_palindromo_com_ultimo_caractere_diferente():
    assert is_palindrome('abca') is False
