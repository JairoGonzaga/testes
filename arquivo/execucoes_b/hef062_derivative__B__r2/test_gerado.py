"""Testes gerados pela condição B (agente) para hef062_derivative."""

import math

import pytest

from alvo import derivative


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: derivada de polinômio de grau 4 com coeficientes [3, 1, 2, 4, 5]
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: derivada de polinômio de grau 2 com coeficientes [1, 2, 3]
    assert derivative([1, 2, 3]) == [2, 6]


def test_c3_r1():
    # [R1/fronteira] Polinômio constante [5]: a derivada é o polinômio nulo, representado como lista vazia, pois a regra define a saída como a derivada na mesma forma (sem termos de grau superior)
    assert derivative([5]) == []


def test_c4_r1():
    # [R1/fronteira] Polinômio de grau 1: a derivada de a0 + a1*x é a1, um polinômio constante
    assert derivative([7, 3]) == [3]


def test_c5_r1():
    # [R1/fronteira] Lista vazia: nenhum coeficiente, portanto a derivada também é vazia
    assert derivative([]) == []


def test_c6_r1():
    # [R1/normal] Coeficientes zero são preservados e multiplicados pelo grau, resultando em zeros na derivada
    assert derivative([0, 0, 0, 1]) == [0, 0, 3]


def test_c7_r1():
    # [R1/normal] Coeficientes negativos são tratados corretamente pela regra de derivação
    assert derivative([-1, -2, -3]) == [-2, -6]


def test_c8_r1():
    # [R1/normal] Polinômio com coeficiente de grau 1 nulo e termo de grau superior não nulo
    assert derivative([1, 0, 4]) == [0, 12]
