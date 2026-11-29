"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Par mais próximo está no meio da lista, com números não ordenados na entrada
    r = find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.0, 2.2), rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Par de valores iguais (distância zero) é retornado
    r = find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.0, 2.0), rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista com exatamente dois elementos retorna os dois ordenados
    r = find_closest_elements([3.0, 1.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 3.0), rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Par mais próximo está nas extremidades da lista
    r = find_closest_elements([1.0, 10.0, 20.0, 1.5])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 1.5), rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Números negativos: par mais próximo entre negativos
    r = find_closest_elements([-5.0, -1.0, -4.8, 3.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-5.0, -4.8), rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Mistura de negativos e positivos cruzando zero
    r = find_closest_elements([-0.5, 4.0, 0.3, 9.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-0.5, 0.3), rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Valores com casas decimais pequenas, par mais próximo bem definido
    r = find_closest_elements([0.1, 0.25, 0.9, 0.27])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((0.25, 0.27), rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Lista com inteiros convertidos a float, par adjacente após ordenação
    r = find_closest_elements([10.0, 7.0, 3.0, 8.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((7.0, 8.0), rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Duplicatas: par de valores repetidos é o mais próximo
    r = find_closest_elements([2.0, 9.0, 4.0, 9.0, 6.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((9.0, 9.0), rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Ordem de retorno (menor, maior) quando o par mais próximo aparece em ordem decrescente na entrada
    r = find_closest_elements([7.5, 1.0, 7.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((7.0, 7.5), rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Números grandes próximos entre si
    r = find_closest_elements([1000.0, 5.0, 1000.5, 300.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1000.0, 1000.5), rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Números muito próximos de zero
    r = find_closest_elements([0.001, 0.0005, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((0.0005, 0.001), rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Lista de comprimento mínimo dois com valores iguais
    r = find_closest_elements([4.0, 4.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((4.0, 4.0), rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Lista de comprimento três: par deve ser escolhido entre os três
    r = find_closest_elements([1.0, 100.0, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 2.0), rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Diferença mínima entre dois pares candidatos (quase empate)
    r = find_closest_elements([1.0, 2.1, 5.0, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.0, 2.1), rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Zero e número negativo muito pequeno próximos
    r = find_closest_elements([0.0, -0.01, 3.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-0.01, 0.0), rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Lista com todos os elementos iguais
    r = find_closest_elements([2.5, 2.5, 2.5])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.5, 2.5), rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/fronteira] Lista com exatamente dois elementos negativos
    r = find_closest_elements([-2.0, -7.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-7.0, -2.0), rel=1e-06, abs=1e-06)
