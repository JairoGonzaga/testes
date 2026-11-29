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
    # [R1/normal] Polinômio constante: a derivada deve ser o polinômio zero (coeficiente único não nulo)
    r = derivative([5])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Polinômio linear simples com termo independente zero
    r = derivative([0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c5_r1():
    # [R1/normal] Polinômio linear com coeficiente angular negativo
    r = derivative([4, -3])
    assert type(r).__name__ == 'list'
    assert r == [-3]


def test_c6_r1():
    # [R1/normal] Polinômio de grau 3 com coeficientes positivos
    r = derivative([1, 1, 1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c7_r1():
    # [R1/normal] Coeficientes negativos em polinômio de grau 2
    r = derivative([-1, -2, -3])
    assert type(r).__name__ == 'list'
    assert r == [-2, -6]


def test_c8_r1():
    # [R1/normal] Coeficientes com zeros intermediários
    r = derivative([2, 0, 0, 3])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 9]


def test_c9_r1():
    # [R1/normal] Coeficiente líder grande, verificando multiplicação pelo expoente
    r = derivative([0, 0, 0, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0, 4]


def test_c10_r1():
    # [R1/normal] Polinômio de grau 5 com coeficientes mistos
    r = derivative([1, -2, 3, -4, 5, -6])
    assert type(r).__name__ == 'list'
    assert r == [-2, 6, -12, 20, -30]


def test_c11_r1():
    # [R1/fronteira] Menor entrada não vazia: lista com um único elemento zero
    r = derivative([0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Menor polinômio com termo variável: dois elementos, o segundo zero
    r = derivative([7, 0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c13_r1():
    # [R1/fronteira] Dois elementos: o menor caso em que a derivada é não trivial
    r = derivative([1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c14_r1():
    # [R1/fronteira] Três elementos: primeiro caso com termo quadrático
    r = derivative([0, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 2]


def test_c15_r1():
    # [R1/fronteira] Coeficientes todos zero em polinômio de grau 3
    r = derivative([0, 0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0]


def test_c16_r1():
    # [R1/fronteira] Coeficiente igual a 1 no termo de grau 1 (sem efeito de multiplicação relevante)
    r = derivative([9, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 0]


def test_c17_r1():
    # [R1/fronteira] Coeficientes com valor absoluto pequeno e sinais alternados
    r = derivative([-1, 1, -1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, -2, 3]


def test_c18_r1():
    # [R1/invalida] Lista vazia: não há polinômio a derivar; regra não define o resultado
    r = derivative([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c20_r1():
    # [R1/invalida] Coeficientes não numéricos (strings) na lista
    r = derivative(['a', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['b']


def test_c22_r1():
    # [R1/normal] Coeficientes floats, verificando a forma da saída com valores não inteiros
    r = derivative([1.5, 2.0, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([2.0, 6.0], rel=1e-06, abs=1e-06)
