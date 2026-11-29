"""Testes gerados pela condição B2 (agente v2) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos quadrados dos ímpares [1,3,2,0] -> 1+9=10
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: apenas negativos e zero -> 0
    assert double_the_difference([-1, -2, 0]) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: ímpar positivo com negativo par ignorado -> 81
    assert double_the_difference([9, -2]) == 81


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: único zero -> 0
    assert double_the_difference([0]) == 0


def test_c5_r1():
    # [R1/normal] Lista vazia retorna 0
    assert double_the_difference([]) == 0


def test_c6_r1():
    # [R1/normal] Um único ímpar positivo: 5 -> 25
    assert double_the_difference([5]) == 25


def test_c7_r1():
    # [R1/normal] Somente pares positivos -> 0
    assert double_the_difference([2, 4, 6, 8]) == 0


def test_c8_r1():
    # [R1/normal] Somente ímpares positivos: 1,3,5 -> 1+9+25=35
    assert double_the_difference([1, 3, 5]) == 35


def test_c9_r1():
    # [R1/normal] Ímpares negativos são ignorados: [-3, 3] -> 9
    assert double_the_difference([-3, 3]) == 9


def test_c10_r1():
    # [R1/normal] Somente ímpares negativos -> 0
    assert double_the_difference([-1, -3, -5]) == 0


def test_c11_r1():
    # [R1/normal] Mistura de ímpares, pares e negativos: [1,-1,2,3,-4,5] -> 1+9+25=35
    assert double_the_difference([1, -1, 2, 3, -4, 5]) == 35


def test_c12_r1():
    # [R1/normal] Ímpar grande: 99 -> 9801
    assert double_the_difference([99]) == 9801


def test_c13_r1():
    # [R1/normal] Repetição de ímpares é somada em cada ocorrência: [3,3] -> 18
    assert double_the_difference([3, 3]) == 18


def test_c14_r1():
    # [R1/fronteira] Limite inferior do zero: 0 não é ímpar, lista [0,1] -> 1
    assert double_the_difference([0, 1]) == 1


def test_c15_r1():
    # [R1/fronteira] Limite do sinal: -1 (negativo) ignorado e 1 (positivo) contado: [-1, 1] -> 1
    assert double_the_difference([-1, 1]) == 1


def test_c16_r1():
    # [R1/fronteira] Par vizinho do ímpar: 2 não contribui, 3 contribui -> 9
    assert double_the_difference([2, 3]) == 9


def test_c17_r1():
    # [R1/fronteira] Fronteira entre ímpar e par ao redor do zero com negativos: [-2,-1,0,1,2] -> 1
    assert double_the_difference([-2, -1, 0, 1, 2]) == 1


def test_c18_r1():
    # [R1/invalida] Floats não inteiros são ignorados mesmo com valor ímpar aparente: [1.5, 3.0, 3] -> 9 (apenas o inteiro 3 conta)
    assert double_the_difference([1.5, 3.0, 3]) == 9


def test_c19_r1():
    # [R1/invalida] Floats não inteiros positivos e negativos são ignorados: [2.5, -0.5] -> 0
    assert double_the_difference([2.5, -0.5]) == 0


def test_c20_r1():
    # [R1/invalida] Strings não são números inteiros e são ignoradas: ['3', 'a', 5] -> 25
    assert double_the_difference(['3', 'a', 5]) == 25


def test_c21_r1():
    # [R1/invalida] None na lista é ignorado: [None, 1] -> 1
    assert double_the_difference([None, 1]) == 1


def test_c22_r1():
    # [R1/invalida] Booleanos não são considerados inteiros válidos pela regra: [True, 3] -> 9
    assert double_the_difference([True, 3]) == 9
