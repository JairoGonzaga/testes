"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef062_derivative."""

import math

import pytest

from alvo import derivative


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: polinômio de grau 4 com coeficientes variados
    r = derivative([3, 1, 2, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 12, 20]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: polinômio de grau 2
    r = derivative([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 6]


def test_c3_r1():
    # [R1/normal] Polinômio constante: derivada deve ser lista vazia ou zeros conforme a forma
    r = derivative([5])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Polinômio linear simples
    r = derivative([0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c5_r1():
    # [R1/normal] Polinômio linear com coeficiente não unitário
    r = derivative([7, 3])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c6_r1():
    # [R1/normal] Polinômio de grau 3 com coeficientes pequenos
    r = derivative([1, 1, 1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c7_r1():
    # [R1/normal] Coeficientes negativos
    r = derivative([-1, -2, -3])
    assert type(r).__name__ == 'list'
    assert r == [-2, -6]


def test_c8_r1():
    # [R1/normal] Coeficientes com sinais mistos
    r = derivative([2, -3, 4, -5])
    assert type(r).__name__ == 'list'
    assert r == [-3, 8, -15]


def test_c9_r1():
    # [R1/normal] Apenas o termo x^3 não nulo
    r = derivative([0, 0, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 3]


def test_c10_r1():
    # [R1/normal] Coeficientes zero intermediários
    r = derivative([1, 0, 2, 0, 3])
    assert type(r).__name__ == 'list'
    assert r == [0, 4, 0, 12]


def test_c11_r1():
    # [R1/normal] Todos os coeficientes zero
    r = derivative([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c12_r1():
    # [R1/normal] Coeficientes grandes mas aritmética simples
    r = derivative([0, 100, 200])
    assert type(r).__name__ == 'list'
    assert r == [100, 400]


def test_c13_r1():
    # [R1/fronteira] Lista de tamanho 2, menor caso não trivial de derivada
    r = derivative([9, 9])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c14_r1():
    # [R1/fronteira] Lista com um único elemento zero
    r = derivative([0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Lista de tamanho 1 com valor negativo
    r = derivative([-4])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/fronteira] Lista de tamanho 3 com primeiro coeficiente zero
    r = derivative([0, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 6]


def test_c17_r1():
    # [R1/fronteira] Lista de tamanho 3 com último coeficiente zero
    r = derivative([1, 2, 0])
    assert type(r).__name__ == 'list'
    assert r == [2, 0]


def test_c18_r1():
    # [R1/fronteira] Coeficiente 1 no termo de grau 1 (fronteira do fator k)
    r = derivative([5, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 0]


def test_c19_r1():
    # [R1/fronteira] Coeficiente 2 no termo de grau 2 para verificar fator k
    r = derivative([0, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [0, 4]


def test_c21_r1():
    # [R1/invalida] Entrada com string em vez de lista de coeficientes
    r = derivative(['a', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['b']
