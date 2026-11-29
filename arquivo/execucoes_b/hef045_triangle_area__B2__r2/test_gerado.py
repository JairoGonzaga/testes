"""Testes gerados pela condição B2 (agente v2) para hef045_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: base 5 e altura 3 resultam em área 7.5
    assert triangle_area(5, 3) == pytest.approx(7.5)


def test_c2_r1():
    # [R1/normal] Base 10 e altura 4 resultam em área 20
    assert triangle_area(10, 4) == 20


def test_c3_r1():
    # [R1/normal] Base 2 e altura 2 resultam em área 2
    assert triangle_area(2, 2) == 2


def test_c4_r1():
    # [R1/normal] Base 7 e altura 6 resultam em área 21
    assert triangle_area(7, 6) == 21


def test_c5_r1():
    # [R1/normal] Base 1 e altura 1 resultam em área 0.5
    assert triangle_area(1, 1) == pytest.approx(0.5)


def test_c6_r1():
    # [R1/normal] Base 3 e altura 5 resultam em área 7.5 (ordem dos argumentos: base é o primeiro)
    assert triangle_area(3, 5) == pytest.approx(7.5)


def test_c7_r1():
    # [R1/normal] Base 9 e altura 9 resultam em área 40.5
    assert triangle_area(9, 9) == pytest.approx(40.5)


def test_c8_r1():
    # [R1/normal] Base 100 e altura 50 resultam em área 2500
    assert triangle_area(100, 50) == 2500


def test_c9_r1():
    # [R1/normal] Base 4 e altura 3 resultam em área 6
    assert triangle_area(4, 3) == 6


def test_c10_r1():
    # [R1/normal] Base 15 e altura 8 resultam em área 60
    assert triangle_area(15, 8) == 60


def test_c11_r1():
    # [R1/normal] Base 6 e altura 5 resultam em área 15
    assert triangle_area(6, 5) == 15


def test_c12_r1():
    # [R1/normal] Base 2.5 e altura 4 resultam em área 5.0
    assert triangle_area(2.5, 4) == pytest.approx(5.0)


def test_c13_r1():
    # [R1/normal] Base 5 e altura 2.5 resultam em área 6.25
    assert triangle_area(5, 2.5) == pytest.approx(6.25)


def test_c14_r1():
    # [R1/normal] Base 8 e altura 7 resultam em área 28
    assert triangle_area(8, 7) == 28


def test_c15_r1():
    # [R1/normal] Base 12 e altura 11 resultam em área 66
    assert triangle_area(12, 11) == 66


def test_c16_r1():
    # [R1/normal] Base 3 e altura 4 resultam em área 6 (argumentos nomeados)
    assert triangle_area(a=3, h=4) == 6


def test_c17_r1():
    # [R1/normal] Base 10 e altura 3 resultam em área 15
    assert triangle_area(10, 3) == 15


def test_c18_r1():
    # [R1/normal] Base 20 e altura 1 resultam em área 10
    assert triangle_area(20, 1) == 10


def test_c19_r1():
    # [R1/normal] Base 1000 e altura 2 resultam em área 1000
    assert triangle_area(1000, 2) == 1000


def test_c20_r1():
    # [R1/normal] Base 0.5 e altura 0.5 resultam em área 0.125
    assert triangle_area(0.5, 0.5) == pytest.approx(0.125)


def test_c21_r1():
    # [R1/fronteira] Base zero resulta em área zero (limite inferior da base)
    assert triangle_area(0, 5) == 0


def test_c22_r1():
    # [R1/fronteira] Altura zero resulta em área zero (limite inferior da altura)
    assert triangle_area(5, 0) == 0
