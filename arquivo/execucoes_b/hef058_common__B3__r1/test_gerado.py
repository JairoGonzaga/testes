"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef058_common."""

import math

import pytest

from alvo import common


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: elementos comuns com duplicatas e ordem não ordenada
    r = common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 653]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: l2 é subconjunto de l1
    r = common([5, 3, 2, 8], [3, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c3_r1():
    # [R1/normal] Listas sem nenhum elemento em comum
    r = common([1, 2, 3], [4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Listas idênticas com elementos repetidos
    r = common([2, 2, 1], [2, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c5_r1():
    # [R1/normal] Ordem do resultado deve ser crescente mesmo quando a entrada está em ordem decrescente
    r = common([9, 7, 5, 3], [3, 5, 7, 9])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 7, 9]


def test_c6_r1():
    # [R1/normal] Elementos negativos em comum
    r = common([-3, -1, 0, 2], [0, -1, 4])
    assert type(r).__name__ == 'list'
    assert r == [-1, 0]


def test_c7_r1():
    # [R1/normal] Strings em comum, verificando ordenação lexicográfica
    r = common(['b', 'a', 'c'], ['c', 'b', 'd'])
    assert type(r).__name__ == 'list'
    assert r == ['b', 'c']


def test_c8_r1():
    # [R1/normal] Um único elemento comum entre listas maiores
    r = common([1, 2, 3, 4], [9, 8, 4, 7])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c9_r1():
    # [R1/fronteira] l1 vazia: não há elementos comuns
    r = common([], [1, 2])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c10_r1():
    # [R1/fronteira] l2 vazia: não há elementos comuns
    r = common([1, 2], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Ambas as listas vazias
    r = common([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Listas com um único elemento igual
    r = common([7], [7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c13_r1():
    # [R1/fronteira] Listas com um único elemento diferente
    r = common([7], [8])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Lista com um elemento contra lista com múltiplas ocorrências do mesmo valor
    r = common([5], [5, 5, 5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c15_r1():
    # [R1/fronteira] Zero como único valor comum
    r = common([0, 1], [0, 2])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c16_r1():
    # [R1/fronteira] Elemento comum que aparece no início de uma lista e no fim da outra
    r = common([4, 1, 2], [3, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c17_r1():
    # [R1/normal] Valores float comuns
    r = common([1.5, 2.5, 3.0], [3.0, 1.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([1.5, 3.0], rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/normal] Listas com elementos mistos (int e str) sem interseção
    r = common([1, 'a'], [2, 'b'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/normal] Listas com muitas duplicatas de elementos comuns
    r = common([1, 1, 1, 2, 2], [2, 2, 3, 1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c20_r1():
    # [R1/normal] Entrada com números maiores, incluindo o próprio valor 653 do exemplo
    r = common([100, 200, 300], [300, 400, 100])
    assert type(r).__name__ == 'list'
    assert r == [100, 300]
