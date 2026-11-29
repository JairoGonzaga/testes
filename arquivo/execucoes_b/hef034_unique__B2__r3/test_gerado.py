"""Testes gerados pela condição B2 (agente v2) para hef034_unique."""

import math

import pytest

from alvo import unique


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove duplicatas e ordena
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_c2_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert unique([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento
    assert unique([7]) == [7]


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos iguais devolve um único elemento
    assert unique([4, 4]) == [4]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos diferentes em ordem crescente
    assert unique([1, 2]) == [1, 2]


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos diferentes em ordem decrescente é ordenada
    assert unique([2, 1]) == [1, 2]


def test_c7_r1():
    # [R1/normal] Lista já ordenada e sem duplicatas permanece igual
    assert unique([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_c8_r1():
    # [R1/normal] Lista em ordem decrescente sem duplicatas é invertida
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_c9_r1():
    # [R1/normal] Todos os elementos iguais resultam em lista com um único elemento
    assert unique([3, 3, 3, 3, 3]) == [3]


def test_c10_r1():
    # [R1/normal] Lista com números negativos e positivos
    assert unique([-1, 5, -1, 0, 5, -3]) == [-3, -1, 0, 5]


def test_c11_r1():
    # [R1/normal] Lista somente com números negativos
    assert unique([-2, -10, -2, -5]) == [-10, -5, -2]


def test_c12_r1():
    # [R1/fronteira] Zero é tratado como um valor comum
    assert unique([0, 0, 0]) == [0]


def test_c13_r1():
    # [R1/normal] Lista com valores grandes ordenados corretamente
    assert unique([1000, 10, 100, 1000, 10]) == [10, 100, 1000]


def test_c14_r1():
    # [R1/normal] Lista com números de muitos dígitos (ordenação numérica, não lexicográfica)
    assert unique([10, 9, 100, 2]) == [2, 9, 10, 100]


def test_c15_r1():
    # [R1/normal] Duplicatas espalhadas no início, meio e fim
    assert unique([2, 1, 3, 2, 1, 3, 2]) == [1, 2, 3]


def test_c16_r1():
    # [R1/normal] Lista de strings é deduplicada e ordenada lexicograficamente
    assert unique(['banana', 'apple', 'banana', 'cherry']) == ['apple', 'banana', 'cherry']


def test_c17_r1():
    # [R1/normal] Números reais com repetições são deduplicados e ordenados
    assert unique([2.5, 1.5, 2.5, 0.5]) == [0.5, 1.5, 2.5]


def test_c18_r1():
    # [R1/fronteira] Lista com dois valores iguais e negativos é reduzida a um
    assert unique([-7, -7]) == [-7]


def test_c19_r1():
    # [R1/normal] Elementos de sublista não são achatados: lista de tuplas deduplicada e ordenada
    assert unique([[2, 1], [1, 2], [2, 1]]) == [[1, 2], [2, 1]]


def test_c20_r1():
    # [R1/normal] Valores mistos positivos, negativos e zero com repetições
    assert unique([0, -1, 1, 0, -1, 1, 2]) == [-1, 0, 1, 2]
