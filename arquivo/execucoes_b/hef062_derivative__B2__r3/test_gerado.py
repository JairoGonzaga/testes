"""Testes gerados pela condição B2 (agente v2) para hef062_derivative."""

import math

import pytest

from alvo import derivative


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: derivada de [3,1,2,4,5] é [1,4,12,20]
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: derivada de [1,2,3] é [2,6]
    assert derivative([1, 2, 3]) == [2, 6]


def test_c3_r1():
    # [R1/normal] Termo constante é descartado: [5] -> []
    assert derivative([5]) == []


def test_c4_r1():
    # [R1/normal] Polinômio linear [7,3] -> [3]
    assert derivative([7, 3]) == [3]


def test_c5_r1():
    # [R1/normal] Polinômio quadrático [0,0,1] -> [0,2]
    assert derivative([0, 0, 1]) == [0, 2]


def test_c6_r1():
    # [R1/normal] Polinômio x^3 [0,0,0,1] -> [0,0,3]
    assert derivative([0, 0, 0, 1]) == [0, 0, 3]


def test_c7_r1():
    # [R1/normal] Coeficientes todos zero geram derivada zero
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_c8_r1():
    # [R1/normal] Coeficientes negativos são tratados corretamente: [1,-2,3] -> [-2,6]
    assert derivative([1, -2, 3]) == [-2, 6]


def test_c9_r1():
    # [R1/normal] Coeficientes negativos com termo constante: [-4,-3,-2,-1] -> [-3,-4,-3]
    assert derivative([-4, -3, -2, -1]) == [-3, -4, -3]


def test_c10_r1():
    # [R1/normal] Coeficientes de grande magnitude: [0,0,1000000] -> [0,2000000]
    assert derivative([0, 0, 1000000]) == [0, 2000000]


def test_c11_r1():
    # [R1/normal] Coeficientes grandes (10**30) são preservados sem perda
    assert derivative([0, 10**30]) == [10**30]


def test_c12_r1():
    # [R1/normal] Derivada de [1,1,1,1,1] -> [1,2,3,4]
    assert derivative([1, 1, 1, 1, 1]) == [1, 2, 3, 4]


def test_c13_r1():
    # [R1/normal] Polinômio de grau 2 com constante 10: [10,20,30] -> [20,60]
    assert derivative([10, 20, 30]) == [20, 60]


def test_c14_r1():
    # [R1/normal] Coeficientes de ponto flutuante: [1.5, 2.5, 3.0] -> [2.5, 6.0]
    assert derivative([1.5, 2.5, 3.0]) == [2.5, 6.0]


def test_c15_r1():
    # [R1/normal] Derivada de x^4 com coeficientes [0,0,0,0,1] -> [0,0,0,4]
    assert derivative([0, 0, 0, 0, 1]) == [0, 0, 0, 4]


def test_c16_r1():
    # [R1/normal] Coeficiente 1 nas posições: [9,1] -> [1]
    assert derivative([9, 1]) == [1]


def test_c17_r1():
    # [R1/fronteira] Menor lista não vazia com termo constante: comprimento 1 resulta em lista vazia
    assert derivative([0]) == []


def test_c18_r1():
    # [R1/fronteira] Comprimento 2 é o menor caso que gera saída não vazia
    assert derivative([0, 1]) == [1]


def test_c19_r1():
    # [R1/fronteira] Lista vazia: nenhum termo, derivada vazia
    assert derivative([]) == []


def test_c20_r1():
    # [R1/normal] Polinômio de grau 5 com coeficientes variados: [2,0,0,0,0,1] -> [0,0,0,0,5]
    assert derivative([2, 0, 0, 0, 0, 1]) == [0, 0, 0, 0, 5]


def test_c21_r1():
    # [R1/normal] Comprimento da saída é uma unidade menor que a entrada para listas não vazias
    assert derivative([4, 5, 6, 7, 8, 9]) == [5, 12, 21, 32, 45]
