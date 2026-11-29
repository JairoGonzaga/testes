"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef045_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: base 5, altura 3 resulta em 7.5
    r = triangle_area(5, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(7.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Base e altura inteiras pequenas, resultado inteiro
    r = triangle_area(4, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Base 10 e altura 10
    r = triangle_area(10, 10)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(50.0, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Base 1 e altura 1, menor área usual
    r = triangle_area(1, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Base 3 e altura 7, produto ímpar
    r = triangle_area(3, 7)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(10.5, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Base 6 e altura 5, produto par
    r = triangle_area(6, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(15.0, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Base e altura passadas como keyword arguments
    r = triangle_area(a=8, h=4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(16.0, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Base decimal e altura inteira
    r = triangle_area(2.5, 4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.0, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Base inteira e altura decimal
    r = triangle_area(4, 2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Base e altura decimais pequenas
    r = triangle_area(1.5, 2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.875, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Base 2 e altura 9
    r = triangle_area(2, 9)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(9.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Base 12 e altura 1
    r = triangle_area(12, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Base zero, limite inferior do domínio positivo, área esperada zero
    r = triangle_area(0, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Altura zero, limite inferior do domínio positivo, área esperada zero
    r = triangle_area(5, 0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Base e altura ambas zero
    r = triangle_area(0, 0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Base pequena positiva próxima de zero
    r = triangle_area(0.001, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.001, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Altura pequena positiva próxima de zero
    r = triangle_area(2, 0.001)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.001, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/fronteira] Base negativa mínima, fora do domínio geométrico
    r = triangle_area(-1, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-1.5, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/invalida] Altura negativa, fora do domínio geométrico
    r = triangle_area(4, -2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-4.0, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/invalida] Base e altura negativas
    r = triangle_area(-3, -3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.5, rel=1e-06, abs=1e-06)
