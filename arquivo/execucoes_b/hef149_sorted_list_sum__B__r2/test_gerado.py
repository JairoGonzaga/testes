"""Testes gerados pela condição B (agente) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Remove palavras de tamanho ímpar e mantém as de tamanho par (exemplo 1 da docstring)
    assert sorted_list_sum(['aa', 'a', 'aaa']) == ['aa']


def test_c2_r1():
    # [R1/normal] Remove as palavras de tamanho ímpar e ordena o resultado (exemplo 2 da docstring)
    assert sorted_list_sum(['ab', 'a', 'aaa', 'cd']) == ['ab', 'cd']


def test_c3_r1():
    # [R1/normal] Ordena pelo comprimento em ordem crescente quando há palavras de comprimentos pares diferentes
    assert sorted_list_sum(['abcd', 'ab', 'abcdef']) == ['ab', 'abcd', 'abcdef']


def test_c4_r1():
    # [R1/normal] Palavras de mesmo comprimento par são ordenadas alfabeticamente
    assert sorted_list_sum(['dd', 'bb', 'cc', 'aa']) == ['aa', 'bb', 'cc', 'dd']


def test_c5_r1():
    # [R1/normal] Duplicatas são mantidas no resultado, pois a lista pode conter duplicatas
    assert sorted_list_sum(['aa', 'bb', 'aa']) == ['aa', 'aa', 'bb']


def test_c6_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert sorted_list_sum([]) == []


def test_c7_r1():
    # [R1/fronteira] Lista com apenas palavras de tamanho ímpar retorna lista vazia
    assert sorted_list_sum(['a', 'aaa', 'ccccc']) == []


def test_c8_r1():
    # [R1/fronteira] Lista com apenas palavras de tamanho par é apenas ordenada
    assert sorted_list_sum(['bbbb', 'aa']) == ['aa', 'bbbb']


def test_c9_r1():
    # [R1/fronteira] Palavra vazia (comprimento 0, par) é mantida e aparece primeiro
    assert sorted_list_sum(['aa', '']) == ['', 'aa']


def test_c10_r1():
    # [R1/fronteira] Lista com uma única palavra de tamanho par
    assert sorted_list_sum(['ab']) == ['ab']


def test_c11_r1():
    # [R1/fronteira] Lista com uma única palavra de tamanho ímpar
    assert sorted_list_sum(['abc']) == []
