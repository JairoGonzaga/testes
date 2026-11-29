"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: remove strings de tamanho ímpar e ordena o restante
    r = sorted_list_sum(['aa', 'a', 'aaa'])
    assert type(r).__name__ == 'list'
    assert r == ['aa']


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: mantém apenas strings de tamanho par, ordenadas
    r = sorted_list_sum(['ab', 'a', 'aaa', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cd']


def test_c3_r1():
    # [R1/normal] Ordenação ascendente por tamanho entre strings de tamanhos pares diferentes
    r = sorted_list_sum(['abcd', 'ab', 'abcdef'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abcd', 'abcdef']


def test_c4_r1():
    # [R1/normal] Strings de mesmo tamanho devem ser ordenadas alfabeticamente
    r = sorted_list_sum(['dd', 'bb', 'cc', 'aa'])
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'bb', 'cc', 'dd']


def test_c5_r1():
    # [R1/normal] Lista com duplicatas deve manter as duplicatas na saída
    r = sorted_list_sum(['aa', 'bb', 'aa'])
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'aa', 'bb']


def test_c6_r1():
    # [R1/normal] Todas as strings de tamanho ímpar: resultado deve ser lista vazia
    r = sorted_list_sum(['a', 'bbb', 'ccccc'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/normal] Todas as strings de tamanho par: nenhuma removida, apenas ordenadas
    r = sorted_list_sum(['zz', 'aa', 'bb'])
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'bb', 'zz']


def test_c8_r1():
    # [R1/normal] Combinação de duplicatas, tamanhos mistos e ordem alfabética
    r = sorted_list_sum(['ba', 'ab', 'a', 'ab', 'xyz'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ab', 'ba']


def test_c9_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    r = sorted_list_sum([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c10_r1():
    # [R1/fronteira] Lista com um único elemento de tamanho par é mantida
    r = sorted_list_sum(['ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento de tamanho ímpar é removida
    r = sorted_list_sum(['abc'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] String vazia (tamanho 0, par) é mantida e aparece primeiro
    r = sorted_list_sum(['ab', '', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['', 'ab', 'cd']


def test_c13_r1():
    # [R1/fronteira] Fronteira entre tamanho ímpar 1 e par 2 na mesma lista
    r = sorted_list_sum(['a', 'bb', 'c', 'dd'])
    assert type(r).__name__ == 'list'
    assert r == ['bb', 'dd']


def test_c14_r1():
    # [R1/fronteira] Fronteira entre tamanho par 2 e ímpar 3 na mesma lista
    r = sorted_list_sum(['abc', 'ab', 'xyz', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cd']


def test_c15_r1():
    # [R1/fronteira] Strings de tamanho 1 (menor ímpar) e 2 (menor par) em conjunto
    r = sorted_list_sum(['b', 'aa', 'c', 'bb'])
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'bb']


def test_c16_r1():
    # [R1/fronteira] Lista com apenas duas strings iguais de tamanho par
    r = sorted_list_sum(['xx', 'xx'])
    assert type(r).__name__ == 'list'
    assert r == ['xx', 'xx']


def test_c17_r1():
    # [R1/normal] Ordenação alfabética usa ordem lexicográfica padrão com letras maiúsculas e minúsculas
    r = sorted_list_sum(['bB', 'Ab', 'aa'])
    assert type(r).__name__ == 'list'
    assert r == ['Ab', 'aa', 'bB']


def test_c18_r1():
    # [R1/normal] Lista original não deve ser alterada pela função (entrada preservada)
    r = sorted_list_sum(['dd', 'a', 'bb'])
    assert type(r).__name__ == 'list'
    assert r == ['bb', 'dd']


def test_c19_r1():
    # [R1/normal] Parâmetro passado por kwargs com nome lst
    r = sorted_list_sum(lst=['cc', 'a', 'bb'])
    assert type(r).__name__ == 'list'
    assert r == ['bb', 'cc']


def test_c21_r1():
    # [R1/normal] Lista longa com muitos elementos de tamanhos variados e duplicatas
    r = sorted_list_sum(['ab', 'c', 'de', 'f', 'ab', 'gh', 'ijk', 'lm'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ab', 'de', 'gh', 'lm']


def test_c22_r1():
    # [R1/normal] Strings com caracteres não alfabéticos, mantendo a regra de tamanho
    r = sorted_list_sum(['a b', '12', 'x!'])
    assert type(r).__name__ == 'list'
    assert r == ['12', 'x!']
