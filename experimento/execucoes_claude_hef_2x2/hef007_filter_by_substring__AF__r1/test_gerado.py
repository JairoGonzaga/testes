import pytest
from alvo import filter_by_substring


# R1 — Filtrar a lista de strings mantendo apenas as que contêm a substring dada.

def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring_filtra_por_a():
    entrada = ['abc', 'bacd', 'cde', 'array']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'array']


def test_r1_preserva_ordem_original_das_strings():
    entrada = ['array', 'abc', 'bacd']
    assert filter_by_substring(entrada, 'a') == ['array', 'abc', 'bacd']


def test_r1_nenhuma_string_contem_a_substring_retorna_lista_vazia():
    entrada = ['abc', 'bacd', 'cde']
    assert filter_by_substring(entrada, 'z') == []


def test_r1_todas_as_strings_contem_a_substring():
    entrada = ['abc', 'bacd', 'array']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'array']


def test_r1_substring_pode_aparecer_no_meio_da_string():
    entrada = ['xxcdxx', 'cd', 'dc']
    assert filter_by_substring(entrada, 'cd') == ['xxcdxx', 'cd']


def test_r1_substring_pode_aparecer_no_final_da_string():
    entrada = ['abcd', 'xyz', 'zd']
    assert filter_by_substring(entrada, 'cd') == ['abcd']


def test_r1_substring_igual_a_string_inteira_e_considerada_contida():
    entrada = ['abc', 'xyz']
    assert filter_by_substring(entrada, 'abc') == ['abc']


def test_r1_string_vazia_na_lista_nao_contem_substring_nao_vazia():
    entrada = ['', 'a']
    assert filter_by_substring(entrada, 'a') == ['a']


def test_r1_substring_vazia_e_contida_em_todas_as_strings():
    entrada = ['abc', '', 'xyz']
    assert filter_by_substring(entrada, '') == ['abc', '', 'xyz']


def test_r1_diferencia_maiusculas_de_minusculas():
    entrada = ['Abc', 'abc']
    assert filter_by_substring(entrada, 'a') == ['abc']


def test_r1_nao_modifica_a_lista_original():
    entrada = ['abc', 'bacd', 'cde', 'array']
    copia = list(entrada)
    filter_by_substring(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc', 'bacd']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado is not entrada
