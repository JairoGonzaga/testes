"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista simétrica em torno da média 2.5
    r = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Três valores inteiros pequenos com média inteira
    r = mean_absolute_deviation([1.0, 2.0, 3.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.6666666666666666, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista com valores repetidos e média não inteira
    r = mean_absolute_deviation([2.0, 2.0, 4.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.8888888888888888, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Valores negativos e positivos misturados
    r = mean_absolute_deviation([-1.0, 1.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Todos os valores negativos
    r = mean_absolute_deviation([-3.0, -1.0, -2.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.6666666666666666, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Valores decimais pequenos
    r = mean_absolute_deviation([0.5, 1.5, 2.5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.6666666666666666, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Lista desordenada (a ordem não deve alterar o resultado)
    r = mean_absolute_deviation([4.0, 1.0, 3.0, 2.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Assimetria: um valor grande puxa a média
    r = mean_absolute_deviation([1.0, 1.0, 10.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Lista com dois elementos distintos
    r = mean_absolute_deviation([0.0, 10.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Valores grandes com pequena dispersão
    r = mean_absolute_deviation([1000.0, 1002.0, 998.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.3333333333333333, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento (dispersão zero)
    r = mean_absolute_deviation([5.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Todos os elementos iguais (dispersão zero)
    r = mean_absolute_deviation([3.0, 3.0, 3.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Lista de zeros (dispersão zero)
    r = mean_absolute_deviation([0.0, 0.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Dois elementos muito próximos
    r = mean_absolute_deviation([1.0, 1.001])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0004999999999999449, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Lista com exatamente dois elementos iguais e negativos
    r = mean_absolute_deviation([-2.0, -2.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Elemento zero entre valores positivos
    r = mean_absolute_deviation([0.0, 2.0, 4.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.3333333333333333, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Valores muito pequenos (ordem de 1e-6)
    r = mean_absolute_deviation([1e-06, 2e-06, 3e-06])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.666666666666668e-07, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/fronteira] Lista com um único elemento negativo passada pelo argumento nomeado numbers
    r = mean_absolute_deviation(numbers=[-4.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)
