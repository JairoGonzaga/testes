"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef002_truncate_number."""

import math

import pytest

from alvo import truncate_number


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 3.5 deve retornar 0.5
    r = truncate_number(3.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Número com parte inteira 1 e fração 0.25
    r = truncate_number(1.25)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.25, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Número com parte inteira 10 e fração 0.75
    r = truncate_number(10.75)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.75, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Número com parte inteira 100 e fração 0.125
    r = truncate_number(100.125)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.125, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Número com fração de três casas decimais
    r = truncate_number(2.345)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.3450000000000002, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Número com fração de um décimo
    r = truncate_number(7.9)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9000000000000004, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Número com parte inteira 5 e fração 0.5
    r = truncate_number(5.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Número com parte inteira 42 e fração 0.01
    r = truncate_number(42.01)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.00999999999999801, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Número com parte inteira 0 e fração 0.9
    r = truncate_number(0.9)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Número com parte inteira 3 e fração 0.999
    r = truncate_number(3.999)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9990000000000001, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Limite inferior: zero, sem parte inteira nem decimal
    r = truncate_number(0.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Número inteiro (parte decimal nula)
    r = truncate_number(4.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Número muito próximo de um inteiro por baixo
    r = truncate_number(2.999999)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9999989999999999, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Número muito pequeno positivo, parte inteira zero
    r = truncate_number(0.001)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.001, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Logo acima de um inteiro: fração pequena
    r = truncate_number(6.001)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.001000000000000334, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/normal] Número com fração exata em binário (0.5) e parte inteira maior
    r = truncate_number(123.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/normal] Número pequeno com parte inteira 1 e fração 0.75
    r = truncate_number(1.75)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.75, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/normal] Número com parte inteira 9 e fração 0.2
    r = truncate_number(9.2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.1999999999999993, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/normal] Número com parte inteira 20 e fração 0.4
    r = truncate_number(20.4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.3999999999999986, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/normal] Número com parte inteira 15 e fração 0.6
    r = truncate_number(15.6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5999999999999996, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/normal] Número com parte inteira 7 e fração 0.333
    r = truncate_number(7.333)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.3330000000000002, rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Número grande com fração simples
    r = truncate_number(1000.25)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.25, rel=1e-06, abs=1e-06)
