"""Testes gerados pela condição B (agente) para hef045_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: base 5 e altura 3 resultam em área 7.5 (5*3/2)
    assert triangle_area(5, 3) == pytest.approx(7.5)


def test_c2_r1():
    # [R1/normal] Base e altura inteiras pares: área é inteira em forma de float (4*6/2 = 12)
    assert triangle_area(4, 6) == pytest.approx(12.0)


def test_c3_r1():
    # [R1/normal] Base e altura decimais: área 2.5 * 4.0 / 2 = 5.0
    assert triangle_area(2.5, 4.0) == pytest.approx(5.0)


def test_c4_r1():
    # [R1/normal] Base 1 e altura 1 resultam em área 0.5
    assert triangle_area(1, 1) == pytest.approx(0.5)


def test_c5_r1():
    # [R1/normal] Base e altura com valores grandes resultam em área exata
    assert triangle_area(1000, 2000) == pytest.approx(1000000.0)


def test_c6_r1():
    # [R1/fronteira] Base zero resulta em área zero
    assert triangle_area(0, 10) == pytest.approx(0.0)


def test_c7_r1():
    # [R1/fronteira] Altura zero resulta em área zero
    assert triangle_area(10, 0) == pytest.approx(0.0)


def test_c8_r1():
    # [R1/fronteira] Base e altura zero resultam em área zero
    assert triangle_area(0, 0) == pytest.approx(0.0)
