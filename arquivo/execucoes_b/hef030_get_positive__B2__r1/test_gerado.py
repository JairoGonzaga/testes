"""Testes gerados pela condição B2 (agente v2) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: mistura de negativos e positivos
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: zero é excluído e positivos repetidos são mantidos
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/normal] Lista somente com positivos: todos são devolvidos na mesma ordem
    assert get_positive([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c4_r1():
    # [R1/normal] Lista somente com negativos: resultado vazio
    assert get_positive([-1, -2, -3]) == []


def test_c5_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert get_positive([]) == []


def test_c6_r1():
    # [R1/fronteira] Zero isolado não é positivo
    assert get_positive([0]) == []


def test_c7_r1():
    # [R1/fronteira] Menor inteiro positivo (1) é incluído
    assert get_positive([1]) == [1]


def test_c8_r1():
    # [R1/fronteira] Menor inteiro negativo (-1) é excluído
    assert get_positive([-1]) == []


def test_c9_r1():
    # [R1/fronteira] Zero entre positivos e negativos é excluído, vizinhos mantidos
    assert get_positive([-1, 0, 1]) == [1]


def test_c10_r1():
    # [R1/normal] Zero repetido várias vezes é sempre excluído
    assert get_positive([0, 0, 0, 5, 0]) == [5]


def test_c11_r1():
    # [R1/normal] Preserva a ordem original dos positivos
    assert get_positive([9, -1, 3, -2, 7, 1]) == [9, 3, 7, 1]


def test_c12_r1():
    # [R1/normal] Preserva duplicatas de positivos
    assert get_positive([4, 4, -4, 4]) == [4, 4, 4]


def test_c13_r1():
    # [R1/normal] Lista com um único elemento negativo
    assert get_positive([-7]) == []


def test_c14_r1():
    # [R1/normal] Lista com um único elemento positivo
    assert get_positive([7]) == [7]


def test_c15_r1():
    # [R1/normal] Números grandes positivos são incluídos
    assert get_positive([10**30, -5, 10]) == [10**30, 10]


def test_c16_r1():
    # [R1/normal] Números grandes negativos são excluídos
    assert get_positive([-10**30, 2]) == [2]


def test_c17_r1():
    # [R1/normal] Floats positivos são incluídos e floats negativos excluídos
    assert get_positive([1.5, -2.5, 0.25, -0.1]) == [1.5, 0.25]


def test_c18_r1():
    # [R1/fronteira] Zero em float (0.0) não é positivo
    assert get_positive([0.0, 0.5]) == [0.5]


def test_c19_r1():
    # [R1/fronteira] Menor float positivo arbitrário (epsilon) é incluído
    assert get_positive([1e-300, -1e-300]) == [1e-300]


def test_c20_r1():
    # [R1/normal] Infinito positivo é incluído
    assert get_positive([float('inf'), -3]) == [float('inf')]


def test_c21_r1():
    # [R1/normal] Infinito negativo é excluído
    assert get_positive([float('-inf'), 4]) == [4]


def test_c22_r1():
    # [R1/normal] Lista de mistura longa com ordem preservada
    assert get_positive([-10, 1, -9, 2, 0, 3, -8, 4, 0, 5]) == [1, 2, 3, 4, 5]
