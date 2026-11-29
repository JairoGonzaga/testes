"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: par mais próximo (2.0, 2.2) no meio da lista, retornado em ordem crescente
    r = find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.0, 2.2), rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores repetidos devem gerar o par (2.0, 2.0)
    r = find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.0, 2.0), rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/fronteira] Lista com exatamente dois elementos (tamanho mínimo válido)
    r = find_closest_elements([1.0, 9.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 9.0), rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/fronteira] Lista com exatamente dois elementos já em ordem decrescente: o retorno deve estar em ordem (menor, maior)
    r = find_closest_elements([9.0, 1.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 9.0), rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Par mais próximo está no início da lista
    r = find_closest_elements([1.0, 1.1, 5.0, 9.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 1.1), rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Par mais próximo está no final da lista
    r = find_closest_elements([1.0, 5.0, 9.0, 9.5])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((9.0, 9.5), rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Lista desordenada: o par mais próximo não é adjacente na entrada
    r = find_closest_elements([10.0, 1.0, 7.0, 3.0, 20.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 3.0), rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Números negativos com par mais próximo cruzando zero ou entre negativos
    r = find_closest_elements([-5.0, -1.0, -1.2, 4.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-1.2, -1.0), rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Par mais próximo envolvendo um negativo e um positivo pequenos
    r = find_closest_elements([-0.3, 10.0, 0.2, 7.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((-0.3, 0.2), rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Números de ponto flutuante com diferenças muito pequenas
    r = find_closest_elements([0.001, 0.5, 0.0015, 2.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((0.001, 0.0015), rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Zero como um dos elementos do par mais próximo
    r = find_closest_elements([0.0, 0.05, 3.0, 8.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((0.0, 0.05), rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Todos os elementos iguais: qualquer par idêntico é válido
    r = find_closest_elements([4.0, 4.0, 4.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((4.0, 4.0), rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/normal] Números inteiros passados como float, com par mais próximo único
    r = find_closest_elements([100.0, 3.0, 50.0, 4.0, 90.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((3.0, 4.0), rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/normal] Vários pares com a mesma distância mínima de 1: deve retornar um deles em ordem crescente
    r = find_closest_elements([1.0, 2.0, 3.0, 4.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1.0, 2.0), rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/normal] Lista maior com par mais próximo perto do centro
    r = find_closest_elements([0.0, 10.0, 20.0, 30.0, 40.0, 50.0, 25.5, 60.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((25.5, 30.0), rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Duas ocorrências do mesmo valor duplicado em posições distantes
    r = find_closest_elements([7.5, 1.0, 3.0, 7.5, 9.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((7.5, 7.5), rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/normal] Par mais próximo com valores grandes e diferença pequena
    r = find_closest_elements([1000.0, 2000.0, 1000.5])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((1000.0, 1000.5), rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/normal] Valores com mesma parte inteira e frações distintas, par mais próximo no meio
    r = find_closest_elements([2.1, 2.9, 2.45, 8.0])
    assert type(r).__name__ == 'tuple'
    assert r == pytest.approx((2.1, 2.45), rel=1e-06, abs=1e-06)
