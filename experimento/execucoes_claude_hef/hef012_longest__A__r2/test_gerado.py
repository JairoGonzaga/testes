import pytest
from alvo import longest


# R1 — Retorna a string mais longa da lista; em caso de empate, a primeira; None se a lista for vazia.

def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_lista_com_um_elemento_retorna_esse_elemento():
    assert longest(['a']) == 'a'


def test_r1_todas_de_mesmo_tamanho_retorna_a_primeira():
    assert longest(['a', 'b', 'c']) == 'a'


def test_r1_retorna_a_mais_longa_entre_varias():
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_r1_mais_longa_no_inicio():
    assert longest(['abcd', 'b', 'cc']) == 'abcd'


def test_r1_mais_longa_no_meio():
    assert longest(['a', 'abc', 'ab']) == 'abc'


def test_r1_empate_no_maior_tamanho_retorna_a_primeira_ocorrencia():
    assert longest(['a', 'bbb', 'cc', 'ddd', 'e']) == 'bbb'


def test_r1_string_vazia_como_unico_elemento_retorna_string_vazia():
    assert longest(['']) == ''


def test_r1_string_vazia_nao_e_mais_longa_que_as_demais():
    assert longest(['', 'a', '']) == 'a'


def test_r1_todas_vazias_retorna_a_primeira_string_vazia():
    assert longest(['', '', '']) == ''
