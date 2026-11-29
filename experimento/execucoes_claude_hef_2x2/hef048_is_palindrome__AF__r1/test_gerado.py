import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo


def test_r1_string_vazia_e_palindromo():
    assert is_palindrome('') is True


def test_r1_palindromo_impar_aba():
    assert is_palindrome('aba') is True


def test_r1_todos_caracteres_iguais():
    assert is_palindrome('aaaaa') is True


def test_r1_nao_palindromo():
    assert is_palindrome('zbcd') is False


def test_r1_caractere_unico_e_palindromo():
    assert is_palindrome('a') is True


def test_r1_palindromo_par():
    assert is_palindrome('abba') is True


def test_r1_quase_palindromo_ultimo_caractere_diferente():
    assert is_palindrome('abca') is False


def test_r1_dois_caracteres_diferentes():
    assert is_palindrome('ab') is False
