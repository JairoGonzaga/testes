"""Testes gerados pela condição B (agente) para hef045_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: base 5 e altura 3 resultam em área 7.5
    assert triangle_area(5, 3) == pytest.approx(7.5)


def test_c2_r1():
    # [R1/normal] Base e altura inteiras pares: área = (4*6)/2 = 12
    assert triangle_area(4, 6) == pytest.approx(12.0)


def test_c3_r1():
    # [R1/normal] Valores decimais: área = (2.5*4.0)/2 = 5.0
    assert triangle_area(2.5, 4.0) == pytest.approx(5.0)


def test_c4_r1():
    # [R1/normal] Base e altura unitárias: área = 0.5
    assert triangle_area(1, 1) == pytest.approx(0.5)


def test_c5_r1():
    # [R1/fronteira] Base zero: área deve ser zero
    assert triangle_area(0, 10) == pytest.approx(0.0)


def test_c6_r1():
    # [R1/fronteira] Altura zero: área deve ser zero
    assert triangle_area(10, 0) == pytest.approx(0.0)


def test_c7_r1():
    # [R1/fronteira] Base e altura zero: área deve ser zero
    assert triangle_area(0, 0) == pytest.approx(0.0)


def test_c8_r1():
    # [R1/normal] Argumentos passados por nome (kwargs) produzem o mesmo resultado do exemplo
    assert triangle_area(a=5, h=3) == pytest.approx(7.5)


def test_c9_r1():
    # [R1/normal] Valores grandes: área = (10**6 * 2*10**6)/2 = 10**12
    assert triangle_area(2*10**6, 10**6) == 10**12
