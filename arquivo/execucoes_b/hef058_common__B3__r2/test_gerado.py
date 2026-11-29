"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef058_common."""

import math

import pytest

from alvo import common


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: elementos comuns com duplicatas e ordem desordenada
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
    # [R1/normal] Listas idênticas com duplicatas
    r = common([2, 2, 1], [2, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c5_r1():
    # [R1/normal] Resultado deve estar ordenado mesmo que as listas estejam em ordem decrescente
    r = common([9, 7, 5, 3], [3, 5, 7, 9])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 7, 9]


def test_c6_r1():
    # [R1/normal] Elemento repetido em ambas as listas deve aparecer uma única vez
    r = common([4, 4, 4], [4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c7_r1():
    # [R1/normal] Valores negativos entre os elementos comuns
    r = common([-3, -1, 0, 2], [0, -3, 5])
    assert type(r).__name__ == 'list'
    assert r == [-3, 0]


def test_c8_r1():
    # [R1/normal] Strings comuns entre as listas, verificando ordenação lexicográfica
    r = common(['b', 'a', 'c'], ['c', 'b', 'd'])
    assert type(r).__name__ == 'list'
    assert r == ['b', 'c']


def test_c9_r1():
    # [R1/normal] Um único elemento comum entre listas maiores
    r = common([1, 2, 3, 10], [7, 8, 10, 11])
    assert type(r).__name__ == 'list'
    assert r == [10]


def test_c10_r1():
    # [R1/normal] Floats comuns entre as listas
    r = common([0.5, 1.5, 2.0], [2.0, 0.5, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 2.0], rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Ambas as listas vazias resultam em lista vazia
    r = common([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Primeira lista vazia, segunda não vazia
    r = common([], [1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Segunda lista vazia, primeira não vazia
    r = common([1, 2, 3], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Listas com exatamente um elemento igual
    r = common([7], [7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c15_r1():
    # [R1/fronteira] Listas com exatamente um elemento diferente
    r = common([7], [8])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/fronteira] Elemento comum no início de uma lista e no fim da outra
    r = common([1, 9, 9], [5, 9, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 9]


def test_c17_r1():
    # [R1/fronteira] Zero como único elemento comum (valor-limite numérico)
    r = common([0, 1], [0, -1])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c18_r1():
    # [R1/fronteira] Lista de um elemento contra lista com todos iguais
    r = common([3], [3, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c19_r1():
    # [R1/invalida] Tipos de elementos incompatíveis entre as listas (int e str sem interseção)
    r = common([1, 2], ['1', '2'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c20_r1():
    # [R1/invalida] Entrada com l1 não sendo lista (tupla no lugar de lista)
    r = common((1, 2, 3), [2, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 3]
