"""Testes gerados pela condição B2 (agente v2) para hef062_derivative."""

import math

import pytest

from alvo import derivative


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: derivada de [3, 1, 2, 4, 5]
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: derivada de [1, 2, 3]
    assert derivative([1, 2, 3]) == [2, 6]


def test_c3_r1():
    # [R1/normal] Polinômio constante [5] tem derivada zero, representada como lista vazia
    assert derivative([5]) == []


def test_c4_r1():
    # [R1/normal] Polinômio linear [0, 1] tem derivada constante 1
    assert derivative([0, 1]) == [1]


def test_c5_r1():
    # [R1/normal] Polinômio linear com termo constante ignorado: [7, 3] -> [3]
    assert derivative([7, 3]) == [3]


def test_c6_r1():
    # [R1/normal] Termo quadrático puro: [0, 0, 1] -> [0, 2]
    assert derivative([0, 0, 1]) == [0, 2]


def test_c7_r1():
    # [R1/normal] Termo cúbico: [0, 0, 0, 1] -> [0, 0, 3]
    assert derivative([0, 0, 0, 1]) == [0, 0, 3]


def test_c8_r1():
    # [R1/normal] Coeficientes zero em todos os termos resultam em derivada com zeros
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_c9_r1():
    # [R1/normal] Coeficientes negativos são tratados corretamente: [1, -2, 3] -> [-2, 6]
    assert derivative([1, -2, 3]) == [-2, 6]


def test_c10_r1():
    # [R1/normal] Coeficientes negativos em todos os termos: [-1, -1, -1] -> [-1, -2]
    assert derivative([-1, -1, -1]) == [-1, -2]


def test_c11_r1():
    # [R1/normal] Coeficiente constante negativo é descartado: [-4, 2] -> [2]
    assert derivative([-4, 2]) == [2]


def test_c12_r1():
    # [R1/normal] Polinômio de grau 5 com coeficientes variados: [2, 0, 0, 0, 0, 1] -> [0, 0, 0, 0, 5]
    assert derivative([2, 0, 0, 0, 0, 1]) == [0, 0, 0, 0, 5]


def test_c13_r1():
    # [R1/normal] Coeficientes grandes são multiplicados corretamente: [0, 1000, 1000] -> [1000, 2000]
    assert derivative([0, 1000, 1000]) == [1000, 2000]


def test_c14_r1():
    # [R1/normal] Entrada com coeficientes repetidos: [1, 1, 1, 1] -> [1, 2, 3]
    assert derivative([1, 1, 1, 1]) == [1, 2, 3]


def test_c15_r1():
    # [R1/normal] Termo de grau 2 com coeficiente 4 e de grau 3 com coeficiente 3
    assert derivative([0, 0, 4, 3]) == [0, 8, 9]


def test_c16_r1():
    # [R1/fronteira] Menor tamanho que gera saída não vazia: lista de dois elementos
    assert derivative([0, 5]) == [5]


def test_c17_r1():
    # [R1/fronteira] Lista de um elemento (limite inferior) produz lista vazia
    assert derivative([9]) == []


def test_c18_r1():
    # [R1/fronteira] Lista vazia: sem coeficientes, derivada vazia
    assert derivative([]) == []


def test_c19_r1():
    # [R1/fronteira] Comprimento da saída é uma unidade menor que a entrada para entradas não vazias
    assert derivative([1, 2, 3, 4, 5, 6]) == [2, 6, 12, 20, 30]


def test_c20_r1():
    # [R1/normal] Coeficientes com valor 1 no grau mais alto: [5, 4, 3, 2, 1] -> [4, 6, 6, 4]
    assert derivative([5, 4, 3, 2, 1]) == [4, 6, 6, 4]
