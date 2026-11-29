"""Testes gerados pela condição B (agente) para hef058_common."""

import math

import pytest

from alvo import common


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: elementos comuns, sem repetição, em ordem crescente
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: ordenação crescente do resultado
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_c3_r1():
    # [R1/normal] Nenhum elemento em comum retorna lista vazia
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_c4_r1():
    # [R1/fronteira] Lista vazia como primeiro argumento retorna lista vazia
    assert common([], [1, 2, 3]) == []


def test_c5_r1():
    # [R1/fronteira] Lista vazia como segundo argumento retorna lista vazia
    assert common([1, 2, 3], []) == []


def test_c6_r1():
    # [R1/fronteira] Ambas as listas vazias retornam lista vazia
    assert common([], []) == []


def test_c7_r1():
    # [R1/normal] Listas idênticas retornam os elementos únicos ordenados
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_c8_r1():
    # [R1/normal] Elementos repetidos em ambas as listas aparecem uma única vez no resultado
    assert common([2, 2, 2, 5], [2, 5, 5]) == [2, 5]


def test_c9_r1():
    # [R1/normal] Elemento presente em apenas uma das listas não aparece no resultado
    assert common([1, 2, 9], [2, 3]) == [2]


def test_c10_r1():
    # [R1/fronteira] Lista com um único elemento em comum
    assert common([7], [7]) == [7]


def test_c11_r1():
    # [R1/normal] Ordenação crescente com números negativos
    assert common([-5, 0, 3, -1], [3, -5, -1, 10]) == [-5, -1, 3]


def test_c12_r1():
    # [R1/normal] Ordenação crescente de strings em comum
    assert common(['pear', 'apple', 'fig'], ['fig', 'pear', 'kiwi']) == ['fig', 'pear']
