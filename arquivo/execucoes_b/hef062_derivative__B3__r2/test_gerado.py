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
    # [R1/normal] Polinômio constante: a derivada deve ser zero
    r = derivative([7])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Polinômio linear simples com coeficiente zero no termo independente
    r = derivative([0, 5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c5_r1():
    # [R1/normal] Todos os coeficientes iguais a 1
    r = derivative([1, 1, 1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c6_r1():
    # [R1/normal] Coeficientes negativos
    r = derivative([-1, -2, -3])
    assert type(r).__name__ == 'list'
    assert r == [-2, -6]


def test_c7_r1():
    # [R1/normal] Mistura de coeficientes positivos e negativos
    r = derivative([2, -3, 4, -5])
    assert type(r).__name__ == 'list'
    assert r == [-3, 8, -15]


def test_c8_r1():
    # [R1/normal] Coeficientes zero em posições intermediárias
    r = derivative([1, 0, 3, 0, 5])
    assert type(r).__name__ == 'list'
    assert r == [0, 6, 0, 20]


def test_c9_r1():
    # [R1/normal] Todos os coeficientes zero
    r = derivative([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c10_r1():
    # [R1/normal] Polinômio de grau 3 com coeficientes pequenos
    r = derivative([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [2, 6, 12]


def test_c11_r1():
    # [R1/normal] Coeficiente único no termo de maior grau após vários zeros
    r = derivative([0, 0, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 6]


def test_c12_r1():
    # [R1/normal] Termo independente grande com demais coeficientes pequenos
    r = derivative([10, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c13_r1():
    # [R1/fronteira] Menor entrada não vazia possível: lista com um único elemento
    r = derivative([5])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Menor polinômio não constante: dois coeficientes
    r = derivative([4, 9])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c15_r1():
    # [R1/fronteira] Dois coeficientes ambos zero
    r = derivative([0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c16_r1():
    # [R1/fronteira] Coeficiente de grau 1 igual a zero, o próximo igual a 1
    r = derivative([9, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 2]


def test_c17_r1():
    # [R1/fronteira] Coeficiente de grau 1 igual a 1 (derivada do termo resulta em 1)
    r = derivative([0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c18_r1():
    # [R1/fronteira] Coeficiente de grau 2 igual a 1 (derivada resulta em 2)
    r = derivative([0, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 2]


def test_c19_r1():
    # [R1/invalida] Lista vazia: não há polinômio, regra não define a saída
    r = derivative([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista (string), fora do domínio da assinatura
    r = derivative('abc')
    assert type(r).__name__ == 'list'
    assert r == ['b', 'cc']
