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
    # [R1/fronteira] Polinômio constante [5]: a derivada é o polinômio nulo, representado por lista vazia
    assert derivative([5]) == []


def test_c4_r1():
    # [R1/fronteira] Polinômio de grau 1 [7, 3]: derivada é a constante 3, representada como [3]
    assert derivative([7, 3]) == [3]


def test_c5_r1():
    # [R1/fronteira] Polinômio com todos os coeficientes zero: a derivada também tem todos os coeficientes zero
    assert derivative([0, 0, 0]) == [0, 0]


def test_c6_r1():
    # [R1/normal] Coeficiente líder zero não é removido: [0, 0, 1] representa x^2, derivada 2x -> [0, 2]
    assert derivative([0, 0, 1]) == [0, 2]


def test_c7_r1():
    # [R1/normal] Coeficientes negativos são tratados corretamente
    assert derivative([-1, -2, -3]) == [-2, -6]


def test_c8_r1():
    # [R1/normal] Coeficientes de ponto flutuante são derivados corretamente
    assert derivative([1.5, 2.0, 3.0]) == [2.0, 6.0]
