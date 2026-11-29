import pytest
from typing import List, Optional

from alvo import longest


# R1 — Retorna a string mais longa; em caso de empate, a primeira; None se a lista for vazia.


def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_lista_com_um_elemento_retorna_esse_elemento():
    assert longest(['a']) == 'a'


def test_r1_lista_com_um_elemento_vazio_retorna_string_vazia():
    assert longest(['']) == ''


def test_r1_todas_strings_de_mesmo_tamanho_retorna_a_primeira():
    assert longest(['a', 'b', 'c']) == 'a'


def test_r1_todas_strings_de_mesmo_tamanho_retorna_primeira_nao_ultima():
    assert longest(['xx', 'yy', 'zz']) == 'xx'


def test_r1_exemplo_docstring_strings_crescentes_retorna_a_maior():
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_r1_maior_no_inicio_retorna_o_primeiro():
    assert longest(['abc', 'a', 'ab']) == 'abc'


def test_r1_maior_no_meio_retorna_o_do_meio():
    assert longest(['a', 'abcd', 'ab']) == 'abcd'


def test_r1_maior_no_fim_retorna_o_ultimo():
    assert longest(['a', 'ab', 'abc']) == 'abc'


def test_r1_empate_no_maximo_retorna_o_primeiro_maximo():
    # Dois elementos de tamanho máximo 3; deve retornar o primeiro deles.
    assert longest(['a', 'abc', 'x', 'def']) == 'abc'


def test_r1_empate_no_maximo_com_maximo_no_fim_retorna_primeiro_do_maximo():
    assert longest(['a', 'bb', 'cc', 'ddd', 'eee']) == 'ddd'


def test_r1_strings_vazias_misturadas_ignoram_vazias_quando_ha_nao_vazias():
    assert longest(['', 'a', '']) == 'a'


def test_r1_apenas_strings_vazias_retorna_a_primeira_vazia():
    result = longest(['', '', ''])
    assert result == ''
    assert result is not None


def test_r1_string_vazia_antes_de_nao_vazia_nao_e_escolhida():
    assert longest(['', 'xyz']) == 'xyz'


def test_r1_string_vazia_depois_de_nao_vazia_nao_altera_resultado():
    assert longest(['xyz', '']) == 'xyz'


def test_r1_tamanhos_diferenciados_por_um_caractere_limite_inferior():
    # Diferença mínima de tamanho: 1 caractere a mais deve vencer.
    assert longest(['ab', 'abc']) == 'abc'
    assert longest(['abc', 'ab']) == 'abc'


def test_r1_tamanhos_iguais_de_um_caractere_retorna_primeiro():
    assert longest(['a', 'b']) == 'a'


def test_r1_retorna_o_objeto_original_da_lista():
    s1 = 'hello'
    s2 = 'world!'
    result = longest([s1, s2])
    assert result is s2


def test_r1_retorno_do_primeiro_empate_e_mesmo_objeto():
    s1 = 'aa'
    s2 = 'bb'
    assert longest([s1, s2]) is s1


def test_r1_strings_com_espacos_contam_no_tamanho():
    assert longest(['a', '  ', 'ab']) == '  '


def test_r1_strings_com_caracteres_unicode_contam_caracteres():
    # 'ção' tem 3 caracteres, 'ab' tem 2.
    assert longest(['ab', 'ção']) == 'ção'


def test_r1_strings_com_numeros_e_simbolos():
    assert longest(['1', '22', '#!?']) == '#!?'
    assert longest(['1', '22', '#!?', '9999']) == '9999'


def test_r1_lista_longa_com_maximo_unico_no_meio():
    entrada = ['a'] * 50 + ['b' * 10] + ['c'] * 50
    assert longest(entrada) == 'b' * 10


def test_r1_lista_longa_todas_iguais_retorna_primeira():
    entrada = ['x'] * 100
    assert longest(entrada) == 'x'


def test_r1_lista_longa_com_empate_no_maximo_retorna_primeira_ocorrencia():
    entrada = ['a'] * 10 + ['bbb'] + ['c'] * 5 + ['ddd'] + ['e']
    assert longest(entrada) == 'bbb'


def test_r1_resultado_e_none_somente_para_lista_vazia():
    assert longest([]) is None
    assert longest(['']) is not None


def test_r1_tipo_de_retorno_e_str_para_entrada_nao_vazia():
    assert isinstance(longest(['abc', 'de']), str)


def test_r1_tipo_de_retorno_none_para_entrada_vazia():
    assert longest([]) is None
