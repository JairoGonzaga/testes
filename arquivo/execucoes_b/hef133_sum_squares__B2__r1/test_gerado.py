"""Testes gerados pela condição B2 (agente v2) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos sem necessidade de arredondamento: soma dos quadrados de [1,2,3] = 14
    assert sum_squares([1, 2, 3]) == 14


def test_c2_r1():
    # [R1/normal] Inteiros positivos: [1,4,9] -> 1+16+81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_c3_r1():
    # [R1/normal] Inteiros ímpares: [1,3,5,7] -> 1+9+25+49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_c4_r1():
    # [R1/normal] Reais com arredondamento para cima: [1.4,4.2,0] -> ceil = [2,5,0] -> 4+25+0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_c5_r1():
    # [R1/normal] Negativo com arredondamento para cima (teto de -2.4 é -2): [-2.4,1,1] -> [-2,1,1] -> 4+1+1 = 6
    assert sum_squares([-2.4, 1, 1]) == 6


def test_c6_r1():
    # [R1/fronteira] Lista vazia: soma vazia é 0
    assert sum_squares([]) == 0


def test_c7_r1():
    # [R1/fronteira] Lista com um único zero
    assert sum_squares([0]) == 0


def test_c8_r1():
    # [R1/fronteira] Valor real positivo pequeno (0.1) arredonda para cima para 1, quadrado 1
    assert sum_squares([0.1]) == 1


def test_c9_r1():
    # [R1/fronteira] Valor real negativo pequeno (-0.1) arredonda para cima para 0 (teto), quadrado 0
    assert sum_squares([-0.1]) == 0


def test_c10_r1():
    # [R1/fronteira] Inteiro exato não é alterado pelo arredondamento: [5] -> 25
    assert sum_squares([5]) == 25


def test_c11_r1():
    # [R1/fronteira] Real logo acima de inteiro sobe para o próximo: 2.000001 -> 3 -> 9
    assert sum_squares([2.000001]) == 9


def test_c12_r1():
    # [R1/fronteira] Real logo abaixo de inteiro: 2.999999 -> 3 -> 9
    assert sum_squares([2.999999]) == 9


def test_c13_r1():
    # [R1/normal] Único elemento real: 1.5 -> 2 -> 4
    assert sum_squares([1.5]) == 4


def test_c14_r1():
    # [R1/normal] Somente negativos inteiros: [-1,-2,-3] -> 1+4+9 = 14
    assert sum_squares([-1, -2, -3]) == 14


def test_c15_r1():
    # [R1/normal] Negativos reais: [-1.5,-2.5] -> ceil = [-1,-2] -> 1+4 = 5
    assert sum_squares([-1.5, -2.5]) == 5


def test_c16_r1():
    # [R1/normal] Mistura de sinais e reais: [-0.5, 0.5, 2.5] -> [0,1,3] -> 0+1+9 = 10
    assert sum_squares([-0.5, 0.5, 2.5]) == 10


def test_c17_r1():
    # [R1/normal] Lista com repetições: [2,2,2] -> 12
    assert sum_squares([2, 2, 2]) == 12


def test_c18_r1():
    # [R1/normal] Lista longa de inteiros 1..10 -> soma dos quadrados = 385
    assert sum_squares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 385


def test_c19_r1():
    # [R1/normal] Lista com zeros e um valor: [0,0,3] -> 9
    assert sum_squares([0, 0, 3]) == 9


def test_c20_r1():
    # [R1/fronteira] Valor grande inteiro sem perda: [1000] -> 1000000
    assert sum_squares([1000]) == 1000000
