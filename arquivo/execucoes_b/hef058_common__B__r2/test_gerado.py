"""Testes gerados pela condição B (agente) para hef058_common."""

import math

import pytest

from alvo import common


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: elementos comuns, sem duplicatas e ordenados
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: resultado ordenado independentemente da ordem de entrada
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_c3_r1():
    # [R1/normal] Listas sem nenhum elemento em comum resultam em lista vazia
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_c4_r1():
    # [R1/fronteira] Primeira lista vazia resulta em lista vazia
    assert common([], [1, 2, 3]) == []


def test_c5_r1():
    # [R1/fronteira] Segunda lista vazia resulta em lista vazia
    assert common([1, 2, 3], []) == []


def test_c6_r1():
    # [R1/fronteira] Ambas as listas vazias resultam em lista vazia
    assert common([], []) == []


def test_c7_r1():
    # [R1/fronteira] Listas idênticas com elementos únicos retornam todos os elementos ordenados
    assert common([3, 1, 2], [2, 3, 1]) == [1, 2, 3]


def test_c8_r1():
    # [R1/fronteira] Elemento repetido em ambas as listas aparece apenas uma vez no resultado
    assert common([7, 7, 7], [7, 7]) == [7]


def test_c9_r1():
    # [R1/fronteira] Um único elemento comum em listas de um elemento
    assert common([5], [5]) == [5]


def test_c10_r1():
    # [R1/normal] Resultado ordenado com números negativos e positivos
    assert common([-3, 0, 4, -1], [4, -1, -3, 9]) == [-3, -1, 4]


def test_c11_r1():
    # [R1/normal] Listas com strings: elementos comuns únicos e ordenados lexicograficamente
    assert common(['b', 'a', 'c', 'a'], ['c', 'a', 'd']) == ['a', 'c']
