"""Testes gerados pela condição B2 (agente v2) para hef058_common."""

import math

import pytest

from alvo import common


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: elementos comuns únicos ordenados
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: resultado ordenado mesmo com a ordem original diferente
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_c3_r1():
    # [R1/normal] Listas sem nenhum elemento em comum devolvem lista vazia
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_c4_r1():
    # [R1/normal] Listas idênticas devolvem todos os elementos únicos ordenados
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_c5_r1():
    # [R1/normal] Elementos repetidos em ambas as listas aparecem uma única vez no resultado
    assert common([2, 2, 2, 3, 3], [2, 3, 3, 3]) == [2, 3]


def test_c6_r1():
    # [R1/normal] Elementos repetidos apenas em uma das listas não geram duplicatas
    assert common([7, 7, 7, 1], [7, 2]) == [7]


def test_c7_r1():
    # [R1/normal] Uma lista vazia como primeiro argumento devolve lista vazia
    assert common([], [1, 2, 3]) == []


def test_c8_r1():
    # [R1/normal] Uma lista vazia como segundo argumento devolve lista vazia
    assert common([1, 2, 3], []) == []


def test_c9_r1():
    # [R1/normal] Ambas as listas vazias devolvem lista vazia
    assert common([], []) == []


def test_c10_r1():
    # [R1/normal] Lista com um único elemento comum
    assert common([9], [9]) == [9]


def test_c11_r1():
    # [R1/normal] Lista com um único elemento sem correspondência
    assert common([9], [8]) == []


def test_c12_r1():
    # [R1/normal] Lista com elementos negativos e positivos em comum, ordenados corretamente
    assert common([-5, 0, 3, -1], [3, -1, -5, 10]) == [-5, -1, 3]


def test_c13_r1():
    # [R1/normal] Strings comuns são devolvidas únicas e em ordem lexicográfica
    assert common(['pera', 'uva', 'maca'], ['uva', 'banana', 'maca', 'uva']) == ['maca', 'uva']


def test_c14_r1():
    # [R1/normal] Entrada com ordem invertida nas duas listas ainda devolve resultado ordenado
    assert common([10, 9, 8, 7], [7, 8, 9, 10]) == [7, 8, 9, 10]


def test_c15_r1():
    # [R1/fronteira] Um único elemento comum no início e outro no fim das listas
    assert common([1, 50, 99], [99, 20, 1]) == [1, 99]


def test_c16_r1():
    # [R1/fronteira] Uma lista contida totalmente dentro da outra devolve a menor delas como conjunto ordenado
    assert common([2, 4], [1, 2, 3, 4, 5]) == [2, 4]


def test_c17_r1():
    # [R1/fronteira] Listas de comprimento um com valores diferentes resultam em lista vazia
    assert common([0], [-0.5]) == []


def test_c18_r1():
    # [R1/fronteira] Zero é tratado como elemento comum normal
    assert common([0, 1], [0, 2]) == [0]


def test_c19_r1():
    # [R1/fronteira] Valores numéricos grandes são comparados e ordenados corretamente
    assert common([10000000000, 5, 999999999999], [999999999999, 10000000000]) == [10000000000, 999999999999]


def test_c20_r1():
    # [R1/invalida] Elementos não comparáveis entre si (ex.: str e int misturados na ordenação) geram TypeError
    with pytest.raises(TypeError):
        common([1, 'a'], [1, 'a'])


def test_c21_r1():
    # [R1/invalida] Argumento não iterável (None) como primeira lista gera TypeError
    with pytest.raises(TypeError):
        common(None, [1, 2])
