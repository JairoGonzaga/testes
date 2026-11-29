"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef000_has_close_elements."""

import math

import pytest

from alvo import has_close_elements


def test_c1_r1():
    # [R1/normal] Lista do exemplo da docstring sem pares próximos (threshold 0.5)
    r = has_close_elements([1.0, 2.0, 3.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Lista do exemplo da docstring com par próximo (2.8 e 3.0) para threshold 0.3
    r = has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Par próximo no início da lista
    r = has_close_elements([1.0, 1.1, 5.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Par próximo no fim da lista
    r = has_close_elements([1.0, 5.0, 9.0, 9.2], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Números iguais formam par (distância zero) com threshold positivo
    r = has_close_elements([2.0, 2.0], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Lista com elementos bem espaçados e sem pares próximos
    r = has_close_elements([0.0, 10.0, 20.0, 30.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Números negativos próximos entre si
    r = has_close_elements([-3.0, -2.9, 4.0], 0.2)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Números negativos e positivos sem pares próximos
    r = has_close_elements([-5.0, -1.0, 2.0, 7.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Valores decimais próximos entre si
    r = has_close_elements([0.11, 0.5, 0.9], 0.05)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] Par próximo não consecutivo na lista (pares distantes na ordem)
    r = has_close_elements([1.0, 8.0, 3.0, 1.05], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Lista de três elementos todos muito próximos
    r = has_close_elements([1.0, 1.01, 1.02], 0.05)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Lista de um único elemento não tem pares
    r = has_close_elements([3.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Lista com dois elementos distantes
    r = has_close_elements([0.0, 100.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Diferença exatamente igual ao threshold (lado de cima do limite; resultado esperado depende do operador < vs <=)
    r = has_close_elements([1.0, 2.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Diferença logo abaixo do threshold (lado de baixo do limite)
    r = has_close_elements([1.0, 1.999], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Diferença logo acima do threshold
    r = has_close_elements([1.0, 2.001], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Threshold zero com elementos distintos
    r = has_close_elements([1.0, 2.0], 0.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] Threshold zero com elementos iguais (distância zero no limite)
    r = has_close_elements([1.0, 1.0], 0.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] Threshold negativo
    r = has_close_elements([1.0, 1.0], -0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] Lista vazia sem elementos para comparar
    r = has_close_elements([], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/fronteira] Threshold muito grande faz qualquer par de números ser considerado próximo
    r = has_close_elements([0.0, 1.0, 50.0], 1000.0)
    assert type(r).__name__ == 'bool'
    assert r == True
