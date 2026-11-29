"""Testes gerados pela condição B (agente) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: MAD de [1,2,3,4] com média 2.5 é 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_c2_r1():
    # [R1/normal] Lista com um único elemento: a média é o próprio valor, desvio zero
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_c3_r1():
    # [R1/normal] Valores idênticos: todos coincidem com a média, MAD igual a zero
    assert mean_absolute_deviation([2.0, 2.0, 2.0]) == pytest.approx(0.0)


def test_c4_r1():
    # [R1/normal] Valores com sinais mistos: média 0, MAD = média de |x|
    assert mean_absolute_deviation([-1.0, 1.0]) == pytest.approx(1.0)


def test_c5_r1():
    # [R1/normal] Valores negativos somente: deve usar valor absoluto da diferença
    assert mean_absolute_deviation([-4.0, -2.0, -6.0, -8.0]) == pytest.approx(1.5)


def test_c6_r1():
    # [R1/normal] Valores decimais: MAD de [1.5, 2.5] com média 2.0 é 0.5
    assert mean_absolute_deviation([1.5, 2.5]) == pytest.approx(0.5)


def test_c7_r1():
    # [R1/fronteira] Lista de dois elementos com grande diferença de magnitude
    assert mean_absolute_deviation([0.0, 100.0]) == pytest.approx(50.0)


def test_c8_r1():
    # [R1/invalida] Lista vazia: a média não está definida, espera-se erro
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
