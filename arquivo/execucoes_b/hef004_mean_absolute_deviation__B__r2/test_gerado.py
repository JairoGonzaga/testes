"""Testes gerados pela condição B (agente) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: média 2.5, desvios absolutos 1.5, 0.5, 0.5, 1.5, média 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_c2_r1():
    # [R1/normal] Lista com um único elemento: o elemento é igual à média, desvio zero
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_c3_r1():
    # [R1/normal] Todos os elementos iguais: nenhum desvio em relação à média
    assert mean_absolute_deviation([3.0, 3.0, 3.0]) == pytest.approx(0.0)


def test_c4_r1():
    # [R1/normal] Valores negativos: média -2, desvios 1, 0, 1, resultado 2/3
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(0.6666666666666666)


def test_c5_r1():
    # [R1/normal] Mistura de valores negativos e positivos com média zero
    assert mean_absolute_deviation([-1.0, 1.0]) == pytest.approx(1.0)


def test_c6_r1():
    # [R1/normal] Dois elementos distintos: média no ponto central, desvio igual à metade da diferença
    assert mean_absolute_deviation([0.0, 10.0]) == pytest.approx(5.0)


def test_c7_r1():
    # [R1/normal] Inteiros são aceitos como elementos numéricos e o resultado é o mesmo do caso com floats
    assert mean_absolute_deviation([1, 2, 3, 4]) == pytest.approx(1.0)


def test_c8_r1():
    # [R1/fronteira] Valores muito pequenos e muito grandes próximos de zero, verificando o cálculo com magnitudes extremas
    assert mean_absolute_deviation([1e-10, 2e-10, 3e-10]) == pytest.approx(6.666666666666666e-11)


def test_c9_r1():
    # [R1/fronteira] Lista vazia: a média e a média dos desvios não estão definidas
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
