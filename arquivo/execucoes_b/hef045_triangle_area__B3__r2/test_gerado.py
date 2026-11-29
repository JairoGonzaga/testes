"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef045_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: base 5, altura 3 deve resultar em 7.5
    r = triangle_area(5, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(7.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Base e altura iguais a 2
    r = triangle_area(2, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Base 10 e altura 4
    r = triangle_area(10, 4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(20.0, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Base 7 e altura 6 (produto ímpar)
    r = triangle_area(7, 6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(21.0, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Base 3 e altura 3
    r = triangle_area(3, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.5, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Base 1 e altura 8
    r = triangle_area(1, 8)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Base 9 e altura 1
    r = triangle_area(9, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.5, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Passagem dos argumentos por nome (kwargs)
    r = triangle_area(a=5, h=3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(7.5, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Base 4 e altura 5 com argumentos posicionais
    r = triangle_area(4, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(10.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Base 12 e altura 2
    r = triangle_area(12, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(12.0, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Base e altura decimais simples (2.5 e 4)
    r = triangle_area(2.5, 4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Base decimal 3.0 e altura 3
    r = triangle_area(3.0, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.5, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Menor base positiva possível (0.1) com altura 2
    r = triangle_area(0.1, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.1, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Altura pequena positiva (0.1) com base 2
    r = triangle_area(2, 0.1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.1, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Base zero com altura positiva (limite inferior da base)
    r = triangle_area(0, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Altura zero com base positiva (limite inferior da altura)
    r = triangle_area(5, 0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Base e altura ambas zero
    r = triangle_area(0, 0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/invalida] Base negativa com altura positiva
    r = triangle_area(-5, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-7.5, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/invalida] Altura negativa com base positiva
    r = triangle_area(5, -3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-7.5, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/invalida] Base e altura negativas
    r = triangle_area(-4, -2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)
