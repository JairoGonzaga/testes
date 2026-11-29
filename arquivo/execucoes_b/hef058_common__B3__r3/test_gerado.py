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
    # [R1/normal] Exemplo 2 da docstring: ordenação crescente do resultado
    r = common([5, 3, 2, 8], [3, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c3_r1():
    # [R1/normal] Listas sem nenhum elemento em comum deve retornar lista vazia
    r = common([1, 2, 3], [4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Listas idênticas: todos os elementos são comuns, sem repetição
    r = common([3, 1, 2], [3, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c5_r1():
    # [R1/normal] Elemento repetido em ambas as listas deve aparecer uma única vez
    r = common([2, 2, 2], [2, 2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c6_r1():
    # [R1/normal] Um único elemento comum entre listas maiores
    r = common([10, 20, 30], [40, 30, 50])
    assert type(r).__name__ == 'list'
    assert r == [30]


def test_c7_r1():
    # [R1/normal] Valores negativos entre os elementos comuns devem ser ordenados corretamente
    r = common([-3, -1, 0, 4], [4, -1, -3, 9])
    assert type(r).__name__ == 'list'
    assert r == [-3, -1, 4]


def test_c8_r1():
    # [R1/normal] Comuns em ordem reversa nas duas listas: resultado deve sair ordenado
    r = common([9, 7, 5], [5, 7, 9])
    assert type(r).__name__ == 'list'
    assert r == [5, 7, 9]


def test_c9_r1():
    # [R1/normal] Strings como elementos comuns, ordenação lexicográfica
    r = common(['b', 'a', 'c'], ['c', 'b', 'd'])
    assert type(r).__name__ == 'list'
    assert r == ['b', 'c']


def test_c10_r1():
    # [R1/normal] Uma das listas com elemento comum único e a outra com muitos elementos
    r = common([7], [1, 2, 3, 4, 5, 6, 7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c11_r1():
    # [R1/fronteira] Primeira lista vazia: não há elementos comuns
    r = common([], [1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Segunda lista vazia: não há elementos comuns
    r = common([1, 2, 3], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Ambas as listas vazias
    r = common([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Listas com um único elemento cada, iguais
    r = common([5], [5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c15_r1():
    # [R1/fronteira] Listas com um único elemento cada, diferentes
    r = common([5], [6])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/fronteira] Zero como elemento comum (valor limite entre negativos e positivos)
    r = common([-1, 0, 1], [0, 2])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c17_r1():
    # [R1/fronteira] Lista com apenas duplicatas do mesmo valor em ambos os lados
    r = common([4, 4, 4, 4], [4])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c18_r1():
    # [R1/fronteira] Todos os elementos de l2 aparecem em l1 (subconjunto)
    r = common([1, 2, 3, 4], [2, 4])
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c19_r1():
    # [R1/fronteira] Todos os elementos de l1 aparecem em l2 (subconjunto invertido)
    r = common([2, 4], [1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c20_r1():
    # [R1/invalida] Entrada com elementos de tipos mistos sem tipo comum (fora do domínio esperado para listas comparáveis)
    r = common([1, 'a'], ['a', 2])
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c21_r1():
    # [R1/normal] Lista longa com muitas duplicatas e poucos comuns
    r = common([1, 1, 2, 2, 3, 3, 9], [3, 3, 9, 9, 8])
    assert type(r).__name__ == 'list'
    assert r == [3, 9]


def test_c22_r1():
    # [R1/normal] Comuns espalhados em posições iniciais, médias e finais
    r = common([0, 5, 10, 15, 20], [20, 12, 5, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 5, 20]
