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
    # [R1/normal] Base 3 e altura 5 resultam em área 7.5
    assert triangle_area(3, 5) == pytest.approx(7.5)


def test_c7_r1():
    # [R1/normal] Base 100 e altura 50 resultam em área 2500
    assert triangle_area(100, 50) == 2500


def test_c8_r1():
    # [R1/normal] Base 9 e altura 8 resultam em área 36
    assert triangle_area(9, 8) == 36


def test_c9_r1():
    # [R1/normal] Base 4 e altura 7 resultam em área 14
    assert triangle_area(4, 7) == 14


def test_c10_r1():
    # [R1/normal] Base 15 e altura 9 resultam em área 67.5
    assert triangle_area(15, 9) == pytest.approx(67.5)


def test_c11_r1():
    # [R1/normal] Base e altura com valores decimais: 2.5 e 4 resultam em área 5.0
    assert triangle_area(2.5, 4) == pytest.approx(5.0)


def test_c12_r1():
    # [R1/normal] Base 6 e altura 3.5 resultam em área 10.5
    assert triangle_area(6, 3.5) == pytest.approx(10.5)


def test_c13_r1():
    # [R1/normal] Argumentos passados por nome (a=5, h=3) produzem o mesmo resultado 7.5
    assert triangle_area(a=5, h=3) == pytest.approx(7.5)


def test_c14_r1():
    # [R1/normal] Base 12 e altura 12 resultam em área 72
    assert triangle_area(12, 12) == 72


def test_c15_r1():
    # [R1/normal] Base 20 e altura 1 resultam em área 10
    assert triangle_area(20, 1) == 10


def test_c16_r1():
    # [R1/fronteira] Base 0 com altura positiva resulta em área 0 (limite inferior da base)
    assert triangle_area(0, 5) == 0


def test_c17_r1():
    # [R1/fronteira] Altura 0 com base positiva resulta em área 0 (limite inferior da altura)
    assert triangle_area(5, 0) == 0


def test_c18_r1():
    # [R1/fronteira] Base e altura ambas 0 resultam em área 0
    assert triangle_area(0, 0) == 0


def test_c19_r1():
    # [R1/fronteira] Base 1 e altura 2 (menor valor positivo inteiro) resultam em área 1
    assert triangle_area(1, 2) == 1


def test_c20_r1():
    # [R1/fronteira] Valores grandes: base 10**6 e altura 2 resultam em área 10**6
    assert triangle_area(10**6, 2) == 10**6


def test_c21_r1():
    # [R1/normal] Passagem mista de argumentos (posicional a=5 e nomeado h=3) produz área 7.5
    assert triangle_area(5, h=3) == pytest.approx(7.5)


def test_c22_r1():
    # [R1/normal] Passagem mista de argumentos (posicional h=3 e nomeado a=5) produz área 7.5
    assert triangle_area(a=5, h=3) == pytest.approx(7.5)


def test_c23_r1():
    # [R1/fronteira] Base 0 e altura 0 passados por nome resultam em área 0
    assert triangle_area(a=0, h=0) == 0
