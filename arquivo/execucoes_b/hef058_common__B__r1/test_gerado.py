"""Testes gerados pela condição B (agente) para hef058_common."""

import math

import pytest

from alvo import common


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: elementos comuns, sem duplicatas, em ordem crescente
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: ordenação crescente do resultado
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_c3_r1():
    # [R1/fronteira] Listas vazias não possuem elementos comuns
    assert common([], []) == []


def test_c4_r1():
    # [R1/fronteira] Uma das listas vazia resulta em lista vazia
    assert common([1, 2, 3], []) == []


def test_c5_r1():
    # [R1/fronteira] Listas sem nenhum elemento em comum resultam em lista vazia
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_c6_r1():
    # [R1/fronteira] Listas idênticas retornam os elementos únicos ordenados
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_c7_r1():
    # [R1/fronteira] Elementos repetidos em ambas as listas aparecem uma única vez no resultado
    assert common([2, 2, 2, 2], [2, 2]) == [2]


def test_c8_r1():
    # [R1/fronteira] Lista de um único elemento comum
    assert common([7], [7]) == [7]


def test_c9_r1():
    # [R1/fronteira] Números negativos são tratados como os demais elementos e ordenados corretamente
    assert common([-3, -1, 0, 2], [0, -1, -5]) == [-1, 0]


def test_c10_r1():
    # [R1/normal] Ordem de entrada não afeta o resultado, que é sempre ordenado
    assert common([9, 4, 7], [7, 9, 4]) == [4, 7, 9]
