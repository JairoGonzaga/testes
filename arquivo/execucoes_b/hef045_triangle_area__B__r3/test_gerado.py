"""Testes gerados pela condição B (agente) para hef045_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: área de triângulo com base 5 e altura 3 deve ser 7.5
    assert triangle_area(5, 3) == pytest.approx(7.5)


def test_c2_r1():
    # [R1/normal] Base e altura inteiras que resultam em área inteira (base 4, altura 6 -> 12)
    assert triangle_area(4, 6) == 12


def test_c3_r1():
    # [R1/normal] Base e altura pares resultando em área fracionária com meio (base 3, altura 3 -> 4.5)
    assert triangle_area(3, 3) == pytest.approx(4.5)


def test_c4_r1():
    # [R1/normal] Valores decimais: base 2.5 e altura 4.0 -> 5.0
    assert triangle_area(2.5, 4.0) == pytest.approx(5.0)


def test_c5_r1():
    # [R1/normal] Base e altura com valor 1 em ambos resulta em 0.5
    assert triangle_area(1, 1) == pytest.approx(0.5)


def test_c6_r1():
    # [R1/fronteira] Base zero resulta em área zero
    assert triangle_area(0, 10) == 0


def test_c7_r1():
    # [R1/fronteira] Altura zero resulta em área zero
    assert triangle_area(10, 0) == 0


def test_c8_r1():
    # [R1/fronteira] Base e altura zero resultam em área zero
    assert triangle_area(0, 0) == 0


def test_c9_r1():
    # [R1/normal] Valores grandes: base 10**6 e altura 2 resultam em 10**6
    assert triangle_area(1000000, 2) == 1000000
