"""Testes gerados pela condição B (agente) para hef062_derivative."""

import math

import pytest

from alvo import derivative


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: derivada de [3, 1, 2, 4, 5] deve ser [1, 4, 12, 20]
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: derivada de [1, 2, 3] deve ser [2, 6]
    assert derivative([1, 2, 3]) == [2, 6]


def test_c3_r1():
    # [R1/fronteira] Polinômio constante [5] tem derivada nula, representada como lista vazia
    assert derivative([5]) == []


def test_c4_r1():
    # [R1/fronteira] Polinômio de grau 1 [7, 3] tem derivada constante [3]
    assert derivative([7, 3]) == [3]


def test_c5_r1():
    # [R1/fronteira] Coeficiente constante não influencia a derivada: [10, 0, 0] resulta em [0, 0]
    assert derivative([10, 0, 0]) == [0, 0]


def test_c6_r1():
    # [R1/fronteira] Lista vazia representa polinômio nulo; derivada é lista vazia
    assert derivative([]) == []


def test_c7_r1():
    # [R1/normal] Coeficientes negativos são tratados corretamente: [0, -1, -2, 3] resulta em [-1, -4, 9]
    assert derivative([0, -1, -2, 3]) == [-1, -4, 9]


def test_c8_r1():
    # [R1/normal] Coeficientes que são zero nos termos de grau>=1 geram zeros na derivada: [1, 0, 0, 4] resulta em [0, 0, 12]
    assert derivative([1, 0, 0, 4]) == [0, 0, 12]
