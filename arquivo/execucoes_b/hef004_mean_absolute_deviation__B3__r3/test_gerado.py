"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de quatro valores inteiros em progressão simples
    r = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Lista com dois valores simétricos em torno da média
    r = mean_absolute_deviation([1.0, 3.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista com três valores em progressão aritmética
    r = mean_absolute_deviation([2.0, 4.0, 6.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.3333333333333333, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Lista com valores negativos e positivos
    r = mean_absolute_deviation([-1.0, 1.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Lista com todos os valores negativos
    r = mean_absolute_deviation([-3.0, -1.0, -2.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.6666666666666666, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Lista com números decimais pequenos
    r = mean_absolute_deviation([0.5, 1.5, 2.5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.6666666666666666, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Lista com valores repetidos, dispersão nula parcial
    r = mean_absolute_deviation([2.0, 2.0, 2.0, 5.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.125, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Lista com valores iguais em toda a extensão, desvio zero
    r = mean_absolute_deviation([7.0, 7.0, 7.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Lista com valores fora de ordem, a ordem não deve alterar o resultado
    r = mean_absolute_deviation([4.0, 1.0, 3.0, 2.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Lista com um outlier grande em relação aos demais
    r = mean_absolute_deviation([1.0, 1.0, 1.0, 10.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.375, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Lista com valores inteiros de magnitude moderada
    r = mean_absolute_deviation([10.0, 20.0, 30.0, 40.0, 50.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(12.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Lista com número ímpar de elementos e média não inteira
    r = mean_absolute_deviation([1.0, 2.0, 4.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.1111111111111112, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Lista mínima com apenas um elemento, desvio deve ser zero
    r = mean_absolute_deviation([5.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Lista com dois elementos iguais, limite inferior de dispersão
    r = mean_absolute_deviation([3.0, 3.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Lista com zero como único valor
    r = mean_absolute_deviation([0.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Lista com zeros e um valor não nulo, borda entre dispersão zero e positiva
    r = mean_absolute_deviation([0.0, 0.0, 1.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.4444444444444445, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Lista com valores muito próximos entre si, dispersão pequena
    r = mean_absolute_deviation([1.0, 1.001])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0004999999999999449, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/fronteira] Lista com inteiros e floats misturados
    r = mean_absolute_deviation([1, 2.0, 3])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.6666666666666666, rel=1e-06, abs=1e-06)
