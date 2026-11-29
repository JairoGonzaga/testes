import pytest
from alvo import filter_by_substring


# R1 — Filtrar a lista de strings mantendo apenas as que contêm a substring dada.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo da docstring: entrada vazia produz saída vazia.
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring_filtra_por_a():
    # Exemplo da docstring: mantém apenas as strings que contêm 'a', na ordem original.
    entrada = ['abc', 'bacd', 'cde', 'array']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'array']


def test_r1_preserva_ordem_original():
    entrada = ['zeta_a', 'beta', 'alfa_a', 'gama_a']
    assert filter_by_substring(entrada, 'a') == ['zeta_a', 'alfa_a', 'gama_a']


def test_r1_nenhuma_string_contem_a_substring_retorna_vazia():
    entrada = ['abc', 'bacd', 'cde']
    assert filter_by_substring(entrada, 'xyz') == []


def test_r1_todas_as_strings_contem_a_substring():
    entrada = ['abc', 'bacd', 'array']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'array']


def test_r1_substring_no_meio_da_string_e_considerada():
    entrada = ['xxbyy', 'b', 'bxx', 'xxx']
    assert filter_by_substring(entrada, 'b') == ['xxbyy', 'b', 'bxx']


def test_r1_substring_igual_a_string_inteira_e_considerada():
    entrada = ['abc', 'xyz']
    assert filter_by_substring(entrada, 'abc') == ['abc']


def test_r1_comparacao_e_sensivel_a_maiusculas():
    # A regra define "contém a substring" de forma literal; 'A' não é 'a'.
    entrada = ['Abc', 'abc']
    assert filter_by_substring(entrada, 'a') == ['abc']


def test_r1_string_vazia_na_lista_so_e_mantida_se_substring_vazia():
    # Uma string vazia só contém a substring vazia.
    entrada = ['', 'a']
    assert filter_by_substring(entrada, 'a') == ['a']


def test_r1_substring_vazia_e_contida_em_qualquer_string():
    # Fronteira: a substring vazia está contida em toda string.
    entrada = ['abc', '', 'xyz']
    assert filter_by_substring(entrada, '') == ['abc', '', 'xyz']


def test_r1_repeticoes_na_lista_sao_mantidas():
    entrada = ['a', 'b', 'a', 'c', 'a']
    assert filter_by_substring(entrada, 'a') == ['a', 'a', 'a']


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['abc', 'bacd', 'cde', 'array']
    copia = list(entrada)
    filter_by_substring(entrada, 'a')
    assert entrada == copia
