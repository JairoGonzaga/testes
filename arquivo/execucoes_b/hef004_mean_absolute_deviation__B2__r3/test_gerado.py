"""Testes gerados pela condição B2 (agente v2) para hef004_mean_absolute_deviation."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: média 2.5, desvios 1.5,0.5,0.5,1.5 -> média 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_c2_r1():
    # [R1/normal] Lista com um único elemento: desvio em relação à média (ele mesmo) é zero
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_c3_r1():
    # [R1/normal] Todos os elementos iguais: nenhum desvio em relação à média
    assert mean_absolute_deviation([3.0, 3.0, 3.0, 3.0]) == pytest.approx(0.0)


def test_c4_r1():
    # [R1/normal] Dois valores simétricos em torno da média: MAD = |a-b|/2
    assert mean_absolute_deviation([1.0, 3.0]) == pytest.approx(1.0)


def test_c5_r1():
    # [R1/normal] Dois valores assimétricos: média 4, desvios 3 e 3 -> MAD 3
    assert mean_absolute_deviation([1.0, 7.0]) == pytest.approx(3.0)


def test_c6_r1():
    # [R1/normal] Valores negativos: média -2, desvios 1 e 1 -> MAD 1
    assert mean_absolute_deviation([-3.0, -1.0]) == pytest.approx(1.0)


def test_c7_r1():
    # [R1/normal] Mistura de negativos e positivos: média 0, desvios 2,1,0,1,2 -> MAD 1.2
    assert mean_absolute_deviation([-2.0, -1.0, 0.0, 1.0, 2.0]) == pytest.approx(1.2)


def test_c8_r1():
    # [R1/normal] Valores inteiros em lista de floats: média 3, desvios 2,1,0,1,2 -> MAD 1.2
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(1.2)


def test_c9_r1():
    # [R1/normal] Outlier aumenta o MAD: média 22, desvios 21,20,19,... (valores 1,2,3,4,100): média 22, MAD = (21+20+19+18+78)/5 = 31.2
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0, 100.0]) == pytest.approx(31.2)


def test_c10_r1():
    # [R1/normal] Valores decimais pequenos: média 0.25, desvios 0.15,0.05,0.05,0.15 -> MAD 0.1
    assert mean_absolute_deviation([0.1, 0.2, 0.3, 0.4]) == pytest.approx(0.1)


def test_c11_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado (mesmo conjunto invertido)
    assert mean_absolute_deviation([4.0, 3.0, 2.0, 1.0]) == pytest.approx(1.0)


def test_c12_r1():
    # [R1/normal] Lista de inteiros Python é aceita e produz o mesmo resultado numérico
    assert mean_absolute_deviation([1, 2, 3, 4]) == pytest.approx(1.0)


def test_c13_r1():
    # [R1/normal] Valores grandes na mesma escala: média 1000, desvios 500 e 500 -> MAD 500
    assert mean_absolute_deviation([500.0, 1500.0]) == pytest.approx(500.0)


def test_c14_r1():
    # [R1/normal] Cinco valores de mesmo desvio em ambos os lados: média 5, desvios 4,2,0,2,4 -> MAD 2.4
    assert mean_absolute_deviation([1.0, 3.0, 5.0, 7.0, 9.0]) == pytest.approx(2.4)


def test_c15_r1():
    # [R1/fronteira] Fronteira de tamanho: menor lista possível com dois elementos distintos
    assert mean_absolute_deviation([0.0, 1.0]) == pytest.approx(0.5)


def test_c16_r1():
    # [R1/fronteira] Fronteira de valor: zero como único valor distinto de outros iguais
    assert mean_absolute_deviation([0.0, 0.0, 0.0, 4.0]) == pytest.approx(1.5)


def test_c17_r1():
    # [R1/fronteira] Fronteira de sinal: média exatamente zero com valores opostos
    assert mean_absolute_deviation([-5.0, 5.0]) == pytest.approx(5.0)


def test_c18_r1():
    # [R1/fronteira] Fronteira de magnitude: valores muito pequenos mantêm precisão proporcional
    assert mean_absolute_deviation([1e-10, 3e-10]) == pytest.approx(1e-10)


def test_c19_r1():
    # [R1/invalida] Lista vazia: a média não está definida, portanto não há MAD a calcular
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista de números: tipo inválido para a média
    with pytest.raises(TypeError):
        mean_absolute_deviation('abc')
