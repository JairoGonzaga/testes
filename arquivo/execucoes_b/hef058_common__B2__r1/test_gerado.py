"""Testes gerados pela condição B2 (agente v2) para hef058_common."""

import math

import pytest

from alvo import common


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: elementos comuns únicos ordenados
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: resultado ordenado mesmo com ordem de entrada diferente
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_c3_r1():
    # [R1/normal] Duplicatas em ambas as listas são removidas do resultado
    assert common([2, 2, 3, 3], [3, 3, 2, 2]) == [2, 3]


def test_c4_r1():
    # [R1/normal] Listas sem nenhum elemento em comum resultam em lista vazia
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_c5_r1():
    # [R1/normal] Listas idênticas retornam os elementos únicos ordenados
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_c6_r1():
    # [R1/normal] Uma das listas com um único elemento comum
    assert common([10, 20, 30], [30]) == [30]


def test_c7_r1():
    # [R1/normal] Elementos negativos comuns são ordenados corretamente
    assert common([-5, -1, 0, 4], [0, -5, 7, -1]) == [-5, -1, 0]


def test_c8_r1():
    # [R1/normal] Strings comuns são retornadas únicas e em ordem lexicográfica
    assert common(['b', 'a', 'c', 'a'], ['c', 'a', 'd']) == ['a', 'c']


def test_c9_r1():
    # [R1/normal] Um elemento comum aparece mais de uma vez em uma das listas e uma só no resultado
    assert common([7, 7, 7, 1], [7, 9]) == [7]


def test_c10_r1():
    # [R1/normal] Números de ponto flutuante comuns são ordenados
    assert common([1.5, 2.25, 0.5], [2.25, 1.5, 9.0]) == [1.5, 2.25]


def test_c11_r1():
    # [R1/normal] Lista de elementos comuns vazia quando as duas listas são vazias
    assert common([], []) == []


def test_c12_r1():
    # [R1/fronteira] Primeira lista vazia resulta em lista vazia
    assert common([], [1, 2, 3]) == []


def test_c13_r1():
    # [R1/fronteira] Segunda lista vazia resulta em lista vazia
    assert common([1, 2, 3], []) == []


def test_c14_r1():
    # [R1/fronteira] Listas de um único elemento iguais
    assert common([4], [4]) == [4]


def test_c15_r1():
    # [R1/fronteira] Listas de um único elemento diferentes
    assert common([4], [5]) == []


def test_c16_r1():
    # [R1/fronteira] Lista de um elemento contida na outra lista de vários elementos
    assert common([9], [1, 9, 2]) == [9]


def test_c17_r1():
    # [R1/fronteira] Valor inteiro grande comum às duas listas
    assert common([10**30, 1], [10**30]) == [10**30]


def test_c18_r1():
    # [R1/fronteira] Zero como único elemento comum
    assert common([0, 1], [0, -1]) == [0]


def test_c19_r1():
    # [R1/normal] Todos os elementos de uma lista estão na outra: resultado é o conjunto ordenado da menor
    assert common([3, 1], [1, 2, 3, 4]) == [1, 3]


def test_c20_r1():
    # [R1/normal] Lista com grande quantidade de repetições cruzadas
    assert common([5, 5, 5, 5, 2, 2], [2, 5, 2, 5]) == [2, 5]


def test_c21_r1():
    # [R1/invalida] Entrada não-lista (inteiro) como primeiro argumento deve gerar erro de tipo ao iterar
    with pytest.raises(TypeError):
        common(5, [1, 2])


def test_c22_r1():
    # [R1/invalida] Entrada não-lista (None) como segundo argumento deve gerar erro de tipo
    with pytest.raises(TypeError):
        common([1, 2], None)
