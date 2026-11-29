"""Testes gerados pela condição B2 (agente v2) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Lista inteira simples [1,2,3]: quadrados 1+4+9 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_c2_r1():
    # [R1/normal] Lista de quadrados perfeitos [1,4,9]: 1+16+81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_c3_r1():
    # [R1/normal] Lista ímpares [1,3,5,7]: 1+9+25+49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_c4_r1():
    # [R1/normal] Floats com arredondamento para cima [1.4,4.2,0] -> [2,5,0]: 4+25+0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_c5_r1():
    # [R1/normal] Negativos com ceiling [-2.4,1,1] -> [-2,1,1]: 4+1+1 = 6
    assert sum_squares([-2.4, 1, 1]) == 6


def test_c6_r1():
    # [R1/normal] Lista de um único elemento inteiro [5]: 25
    assert sum_squares([5]) == 25


def test_c7_r1():
    # [R1/normal] Lista de um único float [2.1] -> ceiling 3, quadrado 9
    assert sum_squares([2.1]) == 9


def test_c8_r1():
    # [R1/normal] Lista de zeros [0,0,0]: soma 0
    assert sum_squares([0, 0, 0]) == 0


def test_c9_r1():
    # [R1/normal] Lista vazia: soma vazia de quadrados é 0
    assert sum_squares([]) == 0


def test_c10_r1():
    # [R1/normal] Apenas negativos inteiros [-1,-2,-3]: 1+4+9 = 14
    assert sum_squares([-1, -2, -3]) == 14


def test_c11_r1():
    # [R1/normal] Floats positivos pequenos [0.1,0.2,0.3] -> [1,1,1]: 3
    assert sum_squares([0.1, 0.2, 0.3]) == 3


def test_c12_r1():
    # [R1/normal] Negativo fracionário próximo de zero [-0.5] -> ceiling 0 (0.5 é arredondado para cima em direção a zero pelo ceil), quadrado 0
    assert sum_squares([-0.5]) == 0


def test_c13_r1():
    # [R1/normal] Mistura de positivos e negativos [-1.5, 2.5] -> [-1, 3]: 1+9 = 10
    assert sum_squares([-1.5, 2.5]) == 10


def test_c14_r1():
    # [R1/fronteira] Valor exatamente inteiro 2.0 não deve ser alterado pelo ceiling: 4
    assert sum_squares([2.0]) == 4


def test_c15_r1():
    # [R1/fronteira] Logo acima de inteiro 2.0000001 -> ceiling 3, quadrado 9
    assert sum_squares([2.0000001]) == 9


def test_c16_r1():
    # [R1/fronteira] Logo abaixo de inteiro 1.9999999 -> ceiling 2, quadrado 4
    assert sum_squares([1.9999999]) == 4


def test_c17_r1():
    # [R1/fronteira] Negativo inteiro -3.0 não deve ser alterado: 9
    assert sum_squares([-3.0]) == 9


def test_c18_r1():
    # [R1/fronteira] Negativo logo acima de -3 (-2.9999) -> ceiling -2, quadrado 4
    assert sum_squares([-2.9999]) == 4


def test_c19_r1():
    # [R1/normal] Lista longa de inteiros 1..10: soma dos quadrados 385
    assert sum_squares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 385


def test_c20_r1():
    # [R1/normal] Elementos repetidos [2,2,2]: 12
    assert sum_squares([2, 2, 2]) == 12


def test_c21_r1():
    # [R1/normal] Floats com parte fracionária grande [3.7, 1.01] -> [4, 2]: 16+4 = 20
    assert sum_squares([3.7, 1.01]) == 20
