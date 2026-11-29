"""Testes gerados pela condição B2 (agente v2) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: média 2.5, desvios 1.5,0.5,0.5,1.5, MAD 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_c2_r1():
    # [R1/normal] Lista com um único elemento: média igual ao elemento, desvio zero
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_c3_r1():
    # [R1/normal] Valores idênticos: todos iguais à média, MAD zero
    assert mean_absolute_deviation([3.0, 3.0, 3.0]) == pytest.approx(0.0)


def test_c4_r1():
    # [R1/normal] Dois valores simétricos: média 1.0, desvios 1 e 1, MAD 1.0
    assert mean_absolute_deviation([0.0, 2.0]) == pytest.approx(1.0)


def test_c5_r1():
    # [R1/normal] Valores inteiros em lista de floats: média 3.0, desvios 2,1,0,1,2, MAD 1.2
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(1.2)


def test_c6_r1():
    # [R1/normal] Valores negativos: média -2.0, desvios 1,0,1, MAD 2/3
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(0.6666666666666666)


def test_c7_r1():
    # [R1/normal] Mistura de negativos e positivos: média 0.0, desvios 2,1,0,1,2, MAD 1.2
    assert mean_absolute_deviation([-2.0, -1.0, 0.0, 1.0, 2.0]) == pytest.approx(1.2)


def test_c8_r1():
    # [R1/normal] Valores fracionários: média 0.5, desvios 0.5 e 0.5, MAD 0.5
    assert mean_absolute_deviation([0.0, 1.0]) == pytest.approx(0.5)


def test_c9_r1():
    # [R1/normal] Valor atípico grande: média 22.0, desvios 21,1,1,1,1,... MAD 4.0
    assert mean_absolute_deviation([1.0, 1.0, 1.0, 1.0, 100.0]) == pytest.approx(31.2)


def test_c10_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado (mesmo conjunto do C1 embaralhado)
    assert mean_absolute_deviation([4.0, 1.0, 3.0, 2.0]) == pytest.approx(1.0)


def test_c11_r1():
    # [R1/normal] Números grandes com diferença pequena: média 1e6, desvios 1, MAD 1.0
    assert mean_absolute_deviation([999999.0, 1000001.0]) == pytest.approx(1.0)


def test_c12_r1():
    # [R1/normal] Três valores assimétricos: média 2.0, desvios 1,0,4, MAD 5/3
    assert mean_absolute_deviation([1.0, 2.0, 6.0]) == pytest.approx(1.6666666666666667)


def test_c13_r1():
    # [R1/normal] Inteiros Python como entrada (aceitos como números): mesmo caso do exemplo
    assert mean_absolute_deviation([1, 2, 3, 4]) == pytest.approx(1.0)


def test_c14_r1():
    # [R1/fronteira] Menor número de elementos com desvio não nulo (dois elementos distintos próximos de zero)
    assert mean_absolute_deviation([0.0, 0.001]) == pytest.approx(0.0005)


def test_c15_r1():
    # [R1/fronteira] Lista de dois elementos iguais no limite inferior de tamanho com resultado zero
    assert mean_absolute_deviation([7.0, 7.0]) == pytest.approx(0.0)


def test_c16_r1():
    # [R1/fronteira] Um elemento zero: média zero, MAD zero
    assert mean_absolute_deviation([0.0]) == pytest.approx(0.0)


def test_c17_r1():
    # [R1/fronteira] Valores muito pequenos próximos de zero (floats de magnitude 1e-9)
    assert mean_absolute_deviation([1e-09, 3e-09]) == pytest.approx(1e-09)


def test_c18_r1():
    # [R1/fronteira] Lista vazia: média indefinida, comportamento de erro previsto pelas regras (divisão por zero)
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_c19_r1():
    # [R1/invalida] Lista contendo NaN: resultado não é um número válido, propagação de NaN
    assert mean_absolute_deviation([1.0, float('nan'), 3.0]) == float('nan')


def test_c20_r1():
    # [R1/invalida] Lista contendo infinito: média e desvios infinitos, MAD infinito
    assert mean_absolute_deviation([1.0, float('inf')]) == float('inf')


def test_c21_r1():
    # [R1/invalida] Elemento não numérico (string) na lista: operação aritmética inválida
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, 'a', 3.0])
