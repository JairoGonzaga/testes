"""Testes gerados pela condição B2 (agente v2) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: MAD de [1,2,3,4] é 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_c2_r1():
    # [R1/normal] Um único elemento: diferença para a média é zero
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_c3_r1():
    # [R1/normal] Todos os elementos iguais: desvio absoluto médio é zero
    assert mean_absolute_deviation([7.0, 7.0, 7.0]) == pytest.approx(0.0)


def test_c4_r1():
    # [R1/normal] Dois elementos: média 2, desvios 1 e 1, MAD = 1.0
    assert mean_absolute_deviation([1.0, 3.0]) == pytest.approx(1.0)


def test_c5_r1():
    # [R1/normal] Dois elementos distantes: média 0, desvios 5 e 5, MAD = 5.0
    assert mean_absolute_deviation([-5.0, 5.0]) == pytest.approx(5.0)


def test_c6_r1():
    # [R1/normal] Valores inteiros de entrada: [1,2,3,4,5] tem média 3 e MAD = (2+1+0+1+2)/5 = 1.2
    assert mean_absolute_deviation([1, 2, 3, 4, 5]) == pytest.approx(1.2)


def test_c7_r1():
    # [R1/normal] Valores negativos: [-1,-2,-3,-4] tem média -2.5 e MAD = 1.0
    assert mean_absolute_deviation([-1.0, -2.0, -3.0, -4.0]) == pytest.approx(1.0)


def test_c8_r1():
    # [R1/normal] Mistura de negativos e positivos: [-3,-1,1,3] tem média 0 e MAD = 2.0
    assert mean_absolute_deviation([-3.0, -1.0, 1.0, 3.0]) == pytest.approx(2.0)


def test_c9_r1():
    # [R1/normal] Valores fracionários: [0.5, 1.5, 2.5] tem média 1.5 e MAD = 2/3
    assert mean_absolute_deviation([0.5, 1.5, 2.5]) == 2/3


def test_c10_r1():
    # [R1/normal] Assimetria: [1,1,1,10] tem média 3.25 e MAD = (2.25*3 + 6.75)/4 = 3.375
    assert mean_absolute_deviation([1.0, 1.0, 1.0, 10.0]) == pytest.approx(3.375)


def test_c11_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado (mesmo conjunto invertido)
    assert mean_absolute_deviation([4.0, 3.0, 2.0, 1.0]) == pytest.approx(1.0)


def test_c12_r1():
    # [R1/normal] Números grandes: [1e6, 2e6, 3e6] tem média 2e6 e MAD = 2e6/3
    assert mean_absolute_deviation([1000000.0, 2000000.0, 3000000.0]) == 2000000.0/3


def test_c13_r1():
    # [R1/normal] Números muito pequenos: [1e-6, 3e-6] tem média 2e-6 e MAD = 1e-6
    assert mean_absolute_deviation([1e-06, 3e-06]) == pytest.approx(1e-06)


def test_c14_r1():
    # [R1/normal] Lista com repetições: [1,1,2,2] tem média 1.5 e MAD = 0.5
    assert mean_absolute_deviation([1.0, 1.0, 2.0, 2.0]) == pytest.approx(0.5)


def test_c15_r1():
    # [R1/normal] Lista com zero e valores: [0,0,0,4] tem média 1 e MAD = (1+1+1+3)/4 = 1.5
    assert mean_absolute_deviation([0.0, 0.0, 0.0, 4.0]) == pytest.approx(1.5)


def test_c16_r1():
    # [R1/fronteira] Duas entradas idênticas: menor lista não trivial com MAD zero
    assert mean_absolute_deviation([2.0, 2.0]) == pytest.approx(0.0)


def test_c17_r1():
    # [R1/fronteira] Dois elementos próximos: [0.0, 0.001] tem MAD = 0.0005
    assert mean_absolute_deviation([0.0, 0.001]) == pytest.approx(0.0005)


def test_c18_r1():
    # [R1/normal] Resultado é sempre não negativo: MAD de [-10, 0, 10] é 20/3
    assert mean_absolute_deviation([-10.0, 0.0, 10.0]) == 20/3


def test_c19_r1():
    # [R1/normal] Elementos com decimais longos: [1.1, 2.2, 3.3] tem média 2.2 e MAD = 2.2/3
    assert mean_absolute_deviation([1.1, 2.2, 3.3]) == 2.2/3


def test_c20_r1():
    # [R1/invalida] Lista vazia: a média não é definida, o que sinaliza entrada inválida
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
