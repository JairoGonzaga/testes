"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Par mais próximo está no meio da lista, com diferença pequena e não trivial
    r = find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.0, 2.2), rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Valores repetidos: o par mais próximo é uma duplicata exata
    r = find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.0, 2.0), rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista mínima com exatamente dois elementos
    r = find_closest_elements([1.0, 3.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 3.0), rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Os dois números mais próximos aparecem no início da lista
    r = find_closest_elements([1.0, 1.1, 5.0, 9.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 1.1), rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Os dois números mais próximos aparecem no final da lista
    r = find_closest_elements([10.0, 2.0, 7.0, 7.5])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((7.0, 7.5), rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Par mais próximo é o de maior valor, em ordem decrescente na entrada
    r = find_closest_elements([9.0, 5.0, 2.0, 0.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((0.0, 2.0), rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Números negativos: par mais próximo entre negativos
    r = find_closest_elements([-10.0, -3.0, -2.9, 4.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-3.0, -2.9), rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Mistura de negativos e positivos; par próximo cruza o zero
    r = find_closest_elements([-0.5, 3.0, 0.4, 8.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-0.5, 0.4), rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Zero e valor muito pequeno positivo são o par mais próximo
    r = find_closest_elements([0.0, 0.001, 1.0, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((0.0, 0.001), rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Números inteiros passados como int (tipo aceito pela lista numérica)
    r = find_closest_elements([4, 8, 15, 16, 23, 42])
    assert type(r).__name__ == 'tuple'
    assert r == (15, 16)


def test_c11_r1():
    # [R1/normal] Números grandes próximos entre si, diferença pequena em magnitude alta
    r = find_closest_elements([1000.0, 2000.0, 1000.5, 3000.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1000.0, 1000.5), rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Ordem de entrada invertida em relação à ordem de retorno esperada
    r = find_closest_elements([2.2, 5.0, 1.0, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.0, 2.2), rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/normal] Três elementos iguais: qualquer par de duplicatas é o mais próximo
    r = find_closest_elements([3.0, 3.0, 3.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((3.0, 3.0), rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/normal] Lista com números quase equidistantes, diferença mínima clara
    r = find_closest_elements([1.0, 2.0, 4.0, 7.0, 7.3])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((7.0, 7.3), rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Limite inferior: lista de exatamente dois elementos iguais
    r = find_closest_elements([5.0, 5.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((5.0, 5.0), rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Limite inferior: lista de dois elementos com um negativo e um positivo
    r = find_closest_elements([-1.0, 1.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-1.0, 1.0), rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Limite: diferença entre pares é idêntica; deve retornar um dos pares válidos
    r = find_closest_elements([1.0, 2.0, 3.0, 4.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 2.0), rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/fronteira] Limite: floats muito próximos entre si mas não idênticos
    r = find_closest_elements([0.1, 0.2, 0.30000001])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((0.1, 0.2), rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/invalida] Entrada inválida: lista contendo infinito, valor fora do domínio numérico finito
    r = find_closest_elements([1.0, float('inf'), 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 2.0), rel=1e-06, abs=1e-06)
