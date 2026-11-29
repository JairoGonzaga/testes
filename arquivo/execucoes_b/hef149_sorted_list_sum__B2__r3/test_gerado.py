"""Testes gerados pela condição B2 (agente v2) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: remove palavra de tamanho ímpar e retorna lista ordenada
    assert sorted_list_sum(['aa', 'a', 'aaa']) == ['aa']


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: remove ímpares e ordena pares restantes
    assert sorted_list_sum(['ab', 'a', 'aaa', 'cd']) == ['ab', 'cd']


def test_c3_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert sorted_list_sum([]) == []


def test_c4_r1():
    # [R1/normal] Todas as palavras de tamanho ímpar são removidas, resultando em lista vazia
    assert sorted_list_sum(['a', 'bbb', 'ccccc']) == []


def test_c5_r1():
    # [R1/normal] Todas as palavras de tamanho par são mantidas
    assert sorted_list_sum(['ab', 'cd', 'efgh']) == ['ab', 'cd', 'efgh']


def test_c6_r1():
    # [R1/normal] Lista ordenada por tamanho crescente (ascendente)
    assert sorted_list_sum(['abcdef', 'ab', 'abcd']) == ['ab', 'abcd', 'abcdef']


def test_c7_r1():
    # [R1/normal] Palavras de mesmo tamanho são ordenadas alfabeticamente
    assert sorted_list_sum(['dd', 'bb', 'cc', 'aa']) == ['aa', 'bb', 'cc', 'dd']


def test_c8_r1():
    # [R1/normal] Ordenação combinada: primeiro por tamanho, depois alfabética nos empates
    assert sorted_list_sum(['zz', 'abcd', 'ab', 'yy', 'aa', 'abcdef']) == ['aa', 'ab', 'yy', 'zz', 'abcd', 'abcdef']


def test_c9_r1():
    # [R1/normal] Duplicatas são mantidas no resultado
    assert sorted_list_sum(['aa', 'aa', 'b']) == ['aa', 'aa']


def test_c10_r1():
    # [R1/normal] Duplicatas de palavras de mesmo tamanho par são preservadas e ordenadas
    assert sorted_list_sum(['bb', 'aa', 'bb', 'aa']) == ['aa', 'aa', 'bb', 'bb']


def test_c11_r1():
    # [R1/normal] Lista com uma única palavra de tamanho par é mantida
    assert sorted_list_sum(['xy']) == ['xy']


def test_c12_r1():
    # [R1/normal] Lista com uma única palavra de tamanho ímpar resulta em lista vazia
    assert sorted_list_sum(['xyz']) == []


def test_c13_r1():
    # [R1/normal] Ordenação alfabética é feita em ordem crescente, não decrescente
    assert sorted_list_sum(['cc', 'ab', 'bc']) == ['ab', 'bc', 'cc']


def test_c14_r1():
    # [R1/fronteira] Palavra de tamanho 0 (string vazia) é de tamanho par e deve ser mantida, vindo antes das demais
    assert sorted_list_sum(['', 'a', 'ab']) == ['', 'ab']


def test_c15_r1():
    # [R1/fronteira] Fronteira entre ímpar e par: tamanho 1 removido e tamanho 2 mantido
    assert sorted_list_sum(['a', 'ab']) == ['ab']


def test_c16_r1():
    # [R1/fronteira] Fronteira entre par e ímpar: tamanho 2 mantido e tamanho 3 removido
    assert sorted_list_sum(['abc', 'ab']) == ['ab']


def test_c17_r1():
    # [R1/fronteira] Palavras de tamanho par na fronteira inferior e superior, ordenadas corretamente
    assert sorted_list_sum(['abcd', 'ab', 'abc', 'a']) == ['ab', 'abcd']


def test_c18_r1():
    # [R1/normal] Lista não é modificada in-place de forma indevida: resultado correto mesmo com entrada desordenada e com ímpares misturados
    assert sorted_list_sum(['bbbb', 'a', 'aa', 'ccc', 'dddd', 'bb']) == ['aa', 'bb', 'bbbb', 'dddd']


def test_c19_r1():
    # [R1/normal] Strings com caracteres não alfabéticos são tratadas pelo tamanho e ordenadas alfabeticamente
    assert sorted_list_sum(['a1', 'b2', 'c']) == ['a1', 'b2']


def test_c20_r1():
    # [R1/normal] Palavras de mesmo tamanho par em ordem alfabética inversa à entrada são reordenadas
    assert sorted_list_sum(['zy', 'wx', 'yz', 'xw']) == ['wx', 'xw', 'yz', 'zy']
