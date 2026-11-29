import pytest
from alvo import longest


# R1 — Retorna a string mais longa da lista; em caso de empate, a primeira;
#      retorna None quando a lista de entrada está vazia.


def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_todas_do_mesmo_tamanho_retorna_a_primeira():
    assert longest(['a', 'b', 'c']) == 'a'


def test_r1_retorna_a_mais_longa():
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_r1_mais_longa_no_inicio():
    assert longest(['abc', 'a', 'ab']) == 'abc'


def test_r1_mais_longa_no_meio():
    assert longest(['a', 'abcd', 'ab']) == 'abcd'


def test_r1_empate_entre_duas_mais_longas_retorna_a_primeira():
    assert longest(['a', 'bbb', 'ccc', 'dd']) == 'bbb'


def test_r1_empate_com_mais_longa_repetida_retorna_primeira_ocorrencia():
    assert longest(['xx', 'yyy', 'zzz']) == 'yyy'


def test_r1_lista_com_um_elemento_retorna_esse_elemento():
    assert longest(['unico']) == 'unico'


def test_r1_string_vazia_como_unico_elemento_retorna_string_vazia():
    assert longest(['']) == ''


def test_r1_string_vazia_nao_vence_strings_nao_vazias():
    assert longest(['', 'a', '']) == 'a'


def test_r1_todas_strings_vazias_retorna_a_primeira():
    assert longest(['', '', '']) == ''
