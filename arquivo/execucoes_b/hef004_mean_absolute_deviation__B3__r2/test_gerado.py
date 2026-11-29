"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista simples de quatro valores crescentes
    r = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Lista com dois valores simétricos em torno da média
    r = mean_absolute_deviation([1.0, 3.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista com três valores inteiros
    r = mean_absolute_deviation([2, 4, 6])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.3333333333333333, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Lista com valores negativos e positivos
    r = mean_absolute_deviation([-1.0, 0.0, 1.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.6666666666666666, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Lista com valores repetidos de média idêntica a todos os elementos
    r = mean_absolute_deviation([5.0, 5.0, 5.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Lista com valores fracionários pequenos
    r = mean_absolute_deviation([0.5, 1.5, 2.5, 3.5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Lista assimétrica com um valor discrepante
    r = mean_absolute_deviation([1.0, 1.0, 1.0, 10.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.375, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Lista somente negativa
    r = mean_absolute_deviation([-4.0, -2.0, -6.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.3333333333333333, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Lista com valores de magnitudes diferentes
    r = mean_absolute_deviation([100.0, 200.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(50.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Lista de cinco valores inteiros consecutivos
    r = mean_absolute_deviation([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.2, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento: desvio em relação à própria média é zero
    r = mean_absolute_deviation([7.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos iguais, limite inferior de dispersão
    r = mean_absolute_deviation([3.0, 3.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Lista com zero e um valor positivo
    r = mean_absolute_deviation([0.0, 1.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Lista com zero como único valor
    r = mean_absolute_deviation([0.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Lista com números muito próximos entre si
    r = mean_absolute_deviation([1.0, 1.0001])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.999999999999449e-05, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Lista com valores grandes e iguais
    r = mean_absolute_deviation([1000000.0, 1000000.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/normal] Lista com ordem invertida produz o mesmo desvio
    r = mean_absolute_deviation([4.0, 3.0, 2.0, 1.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Lista com soma próxima de zero e valores opostos
    r = mean_absolute_deviation([-3.0, 3.0, -1.0, 1.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)
