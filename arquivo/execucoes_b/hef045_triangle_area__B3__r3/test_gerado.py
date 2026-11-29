"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef045_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: base 5, altura 3 resulta em área 7.5
    r = triangle_area(5, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(7.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Base e altura inteiras pequenas e iguais
    r = triangle_area(4, 4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(8.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Base 10 e altura 2, área esperada 10.0
    r = triangle_area(10, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(10.0, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Base 2 e altura 10
    r = triangle_area(2, 10)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(10.0, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Base e altura em ponto flutuante
    r = triangle_area(3.0, 2.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.0, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Base com valor fracionário e altura inteira
    r = triangle_area(2.5, 4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.0, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Argumentos passados por nome (keyword) em vez de posição
    r = triangle_area(a=5, h=3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(7.5, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Base 7 e altura 6, produto par, área inteira em float
    r = triangle_area(7, 6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(21.0, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Base 9 e altura 1
    r = triangle_area(9, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.5, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Base 1 e altura 9
    r = triangle_area(1, 9)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.5, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Base e altura com valores decimais pequenos
    r = triangle_area(0.5, 0.4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.1, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Base e altura grandes porém pequenas o suficiente para cálculo rápido
    r = triangle_area(100, 50)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2500.0, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Base zero: área esperada zero pela fórmula base*altura/2
    r = triangle_area(0, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Altura zero: área esperada zero
    r = triangle_area(5, 0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Ambos zero: área esperada zero
    r = triangle_area(0, 0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Base igual a 1 e altura igual a 1, menor área inteira positiva
    r = triangle_area(1, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Base negativa mínima pequena com altura positiva, sinal da área conforme fórmula
    r = triangle_area(-1, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-1.0, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/fronteira] Altura negativa com base positiva, sinal da área conforme fórmula
    r = triangle_area(2, -1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-1.0, rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Base e altura pequenas com resultado fracionário exato
    r = triangle_area(3, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c23_r1():
    # [R1/normal] Base 6 e altura 5, área 15.0
    r = triangle_area(6, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(15.0, rel=1e-06, abs=1e-06)


def test_c24_r1():
    # [R1/normal] Base e altura inteiras ímpares pequenas
    r = triangle_area(3, 7)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(10.5, rel=1e-06, abs=1e-06)


def test_c25_r1():
    # [R1/normal] Base e altura com um argumento posicional e outro por nome
    r = triangle_area(8, h=2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(8.0, rel=1e-06, abs=1e-06)
