"""Testes gerados pela condição B2 (agente v2) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: remove a string de comprimento ímpar e retorna a lista restante ordenada
    assert sorted_list_sum(['aa', 'a', 'aaa']) == ['aa']


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: remove os ímpares e ordena o restante
    assert sorted_list_sum(['ab', 'a', 'aaa', 'cd']) == ['ab', 'cd']


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia
    assert sorted_list_sum([]) == []


def test_c4_r1():
    # [R1/normal] Todas as strings têm comprimento ímpar: todas são removidas
    assert sorted_list_sum(['a', 'bbb', 'ccccc']) == []


def test_c5_r1():
    # [R1/normal] Todas as strings têm comprimento par: nenhuma é removida
    assert sorted_list_sum(['aa', 'bbbb', 'cccccc']) == ['aa', 'bbbb', 'cccccc']


def test_c6_r1():
    # [R1/normal] Lista já ordenada pela regra deve permanecer igual
    assert sorted_list_sum(['ab', 'cd', 'efgh']) == ['ab', 'cd', 'efgh']


def test_c7_r1():
    # [R1/normal] Lista em ordem inversa deve ser reordenada por comprimento crescente
    assert sorted_list_sum(['abcd', 'ef', 'gh']) == ['ef', 'gh', 'abcd']


def test_c8_r1():
    # [R1/normal] Strings de mesmo comprimento par são ordenadas alfabeticamente
    assert sorted_list_sum(['zz', 'aa', 'mm']) == ['aa', 'mm', 'zz']


def test_c9_r1():
    # [R1/normal] Duplicatas são mantidas no resultado
    assert sorted_list_sum(['aa', 'aa', 'bb']) == ['aa', 'aa', 'bb']


def test_c10_r1():
    # [R1/normal] Duplicatas de comprimento ímpar são removidas integralmente, mantendo as pares
    assert sorted_list_sum(['x', 'x', 'yy', 'yy']) == ['yy', 'yy']


def test_c11_r1():
    # [R1/normal] Ordenação alfabética entre strings de mesmo comprimento par com ordem original misturada
    assert sorted_list_sum(['cc', 'bbbb', 'aa', 'dddd', 'bb']) == ['aa', 'bb', 'cc', 'bbbb', 'dddd']


def test_c12_r1():
    # [R1/normal] Uma única string de comprimento par é retornada na lista
    assert sorted_list_sum(['ab']) == ['ab']


def test_c13_r1():
    # [R1/normal] Uma única string de comprimento ímpar resulta em lista vazia
    assert sorted_list_sum(['abc']) == []


def test_c14_r1():
    # [R1/fronteira] String de comprimento 0 (par) não é removida
    assert sorted_list_sum(['', 'a', 'bb']) == ['', 'bb']


def test_c15_r1():
    # [R1/fronteira] Limite: comprimento 1 (ímpar) é removido e comprimento 2 (par) é mantido
    assert sorted_list_sum(['a', 'bb']) == ['bb']


def test_c16_r1():
    # [R1/fronteira] Limite: comprimentos 2 e 3 adjacentes, apenas o par é mantido
    assert sorted_list_sum(['abc', 'de']) == ['de']


def test_c17_r1():
    # [R1/normal] Strings com caracteres não alfabéticos e espaços contam pelo comprimento
    assert sorted_list_sum(['a b', '12', '!!!!']) == ['12', '!!!!']


def test_c18_r1():
    # [R1/normal] Comprimentos mistos com ordenação por comprimento antes da alfabética
    assert sorted_list_sum(['bbbbbb', 'aa', 'cccc', 'dd']) == ['aa', 'dd', 'cccc', 'bbbbbb']


def test_c19_r1():
    # [R1/normal] Ordenação alfabética considera letras maiúsculas e minúsculas conforme ordem Python
    assert sorted_list_sum(['bb', 'Aa', 'aa']) == ['Aa', 'aa', 'bb']


def test_c20_r1():
    # [R1/normal] Lista grande com vários comprimentos, duplicatas e ímpares misturados
    assert sorted_list_sum(['ccc', 'ab', 'ba', 'xyz', 'ab', 'zz', 'qqqq', 'a']) == ['ab', 'ab', 'ba', 'zz', 'qqqq']


def test_c21_r1():
    # [R1/invalida] Entrada não-lista (inteiro) deve gerar erro, pois a lista deve conter strings
    with pytest.raises(TypeError):
        sorted_list_sum(5)
