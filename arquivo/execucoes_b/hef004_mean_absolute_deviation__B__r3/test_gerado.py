"""Testes gerados pela condição B (agente) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista [1,2,3,4] tem média 2.5 e desvios absolutos médios 1.5,0.5,0.5,1.5, cuja média é 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_c2_r1():
    # [R1/normal] Lista com um único elemento: a média é o próprio elemento, logo o desvio é zero
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_c3_r1():
    # [R1/normal] Lista com todos os elementos iguais: nenhum desvio em relação à média, resultado zero
    assert mean_absolute_deviation([2.0, 2.0, 2.0]) == pytest.approx(0.0)


def test_c4_r1():
    # [R1/normal] Lista com dois elementos [1,3]: média 2, desvios 1 e 1, resultado 1.0
    assert mean_absolute_deviation([1.0, 3.0]) == pytest.approx(1.0)


def test_c5_r1():
    # [R1/normal] Valores negativos: [-1,-2,-3,-4] tem média -2.5 e MAD 1.0, pois o cálculo usa valor absoluto da diferença
    assert mean_absolute_deviation([-1.0, -2.0, -3.0, -4.0]) == pytest.approx(1.0)


def test_c6_r1():
    # [R1/normal] Mistura de valores positivos e negativos: [-1,1] tem média 0 e desvios 1 e 1, resultado 1.0
    assert mean_absolute_deviation([-1.0, 1.0]) == pytest.approx(1.0)


def test_c7_r1():
    # [R1/normal] Valores não inteiros: [0.5,1.5] tem média 1.0 e desvios 0.5 e 0.5, resultado 0.5
    assert mean_absolute_deviation([0.5, 1.5]) == pytest.approx(0.5)


def test_c8_r1():
    # [R1/fronteira] Ordem dos elementos não altera o resultado: a mesma lista em ordem invertida produz o mesmo MAD
    assert mean_absolute_deviation([4.0, 3.0, 2.0, 1.0]) == pytest.approx(1.0)


def test_c9_r1():
    # [R1/invalida] Lista vazia: a média e o MAD não são definidos pela regra; a função deve sinalizar erro (ZeroDivisionError ao dividir pela quantidade de elementos)
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
