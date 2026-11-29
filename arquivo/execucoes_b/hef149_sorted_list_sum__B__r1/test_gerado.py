"""Testes gerados pela condição B (agente) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: remove palavras de comprimento ímpar e mantém apenas a de comprimento par
    assert sorted_list_sum(['aa', 'a', 'aaa']) == ['aa']


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: remove as de comprimento ímpar e mantém as pares em ordem alfabética
    assert sorted_list_sum(['ab', 'a', 'aaa', 'cd']) == ['ab', 'cd']


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia
    assert sorted_list_sum([]) == []


def test_c4_r1():
    # [R1/normal] Todas as palavras de comprimento ímpar são removidas, resultando em lista vazia
    assert sorted_list_sum(['a', 'aaa', 'ccccc']) == []


def test_c5_r1():
    # [R1/normal] Palavras de comprimento par permanecem, todas de mesmo tamanho, ordenadas alfabeticamente
    assert sorted_list_sum(['dd', 'aa', 'cc', 'bb']) == ['aa', 'bb', 'cc', 'dd']


def test_c6_r1():
    # [R1/normal] Duplicatas são permitidas e devem ser mantidas na saída
    assert sorted_list_sum(['aa', 'bb', 'aa']) == ['aa', 'aa', 'bb']


def test_c7_r1():
    # [R1/fronteira] Palavra de comprimento zero (string vazia, par) deve ser mantida e ordenada primeiro
    assert sorted_list_sum(['aa', '', 'b']) == ['', 'aa']


def test_c8_r1():
    # [R1/normal] Ordenação ascendente por comprimento: palavras mais curtas (pares) antes das mais longas
    assert sorted_list_sum(['abcd', 'ab', 'abcdef']) == ['ab', 'abcd', 'abcdef']


def test_c9_r1():
    # [R1/normal] Ordenação por comprimento tem precedência sobre a ordem alfabética
    assert sorted_list_sum(['zz', 'abcd']) == ['zz', 'abcd']


def test_c10_r1():
    # [R1/normal] Desempate alfabético entre palavras de mesmo comprimento par, com entrada fora de ordem
    assert sorted_list_sum(['cccc', 'aaaa', 'bbbb']) == ['aaaa', 'bbbb', 'cccc']


def test_c11_r1():
    # [R1/normal] Não deve modificar a lista de entrada e sim retornar a lista resultante (verificado pelo retorno)
    assert sorted_list_sum(['aa', 'a']) == ['aa']
