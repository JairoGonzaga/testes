import pytest
from alvo import filter_by_substring


# R1 — Filtra a lista de strings mantendo apenas as que contêm a substring dada.

def test_r1_lista_vazia_retorna_lista_vazia():
    # R1: exemplo da docstring com entrada vazia
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring_filtra_strings_que_contem_substring():
    # R1: exemplo da docstring
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_nenhuma_string_contem_substring_retorna_lista_vazia():
    # R1: nenhuma string contém a substring
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_r1_todas_as_strings_contem_substring_retorna_todas():
    # R1: todas as strings contêm a substring
    assert filter_by_substring(['abc', 'bacd', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_preserva_ordem_original_da_lista():
    # R1: a ordem das strings filtradas deve ser a da entrada
    assert filter_by_substring(['xa', 'ya', 'za'], 'a') == ['xa', 'ya', 'za']
    assert filter_by_substring(['za', 'ya', 'xa'], 'a') == ['za', 'ya', 'xa']


def test_r1_substring_pode_estar_em_qualquer_posicao_da_string():
    # R1: substring no início, meio e fim
    assert filter_by_substring(['abc', 'xbx', 'cxb'], 'b') == ['abc', 'xbx', 'cxb']


def test_r1_substring_vazia_contida_em_todas_as_strings():
    # R1: a substring vazia é contida em qualquer string (fronteira)
    assert filter_by_substring(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_r1_string_vazia_na_entrada_so_passa_se_substring_for_vazia():
    # R1: valor-limite — string vazia só contém a substring vazia
    assert filter_by_substring([''], 'a') == []
    assert filter_by_substring([''], '') == ['']


def test_r1_distingue_maiusculas_e_minusculas():
    # R1: a comparação de substring é a correspondência literal de caracteres
    assert filter_by_substring(['Abc', 'abc'], 'a') == ['abc']


def test_r1_substring_maior_que_a_string_nao_e_contida():
    # R1: valor-limite — substring mais longa que a string não ocorre nela
    assert filter_by_substring(['ab'], 'abc') == []


def test_r1_substring_igual_a_string_e_contida():
    # R1: valor-limite — substring idêntica à string
    assert filter_by_substring(['abc', 'x'], 'abc') == ['abc']


def test_r1_nao_modifica_lista_de_entrada():
    # R1: a lista original não deve ser alterada pelo filtro
    entrada = ['abc', 'cde', 'array']
    copia = list(entrada)
    filter_by_substring(entrada, 'a')
    assert entrada == copia


@pytest.mark.parametrize(
    "strings, substring, esperado",
    [
        ([], 'a', []),
        (['abc', 'bacd', 'cde', 'array'], 'a', ['abc', 'bacd', 'array']),
        (['abc', 'bacd', 'cde', 'array'], 'cd', ['bacd', 'cde']),
        (['abc', 'bacd', 'cde', 'array'], 'z', []),
    ],
)
def test_r1_parametrizado_casos_representativos(strings, substring, esperado):
    # R1: combinações representativas da regra de filtragem
    assert filter_by_substring(strings, substring) == esperado
