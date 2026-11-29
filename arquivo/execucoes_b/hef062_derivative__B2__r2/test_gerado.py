"""Testes gerados pela condição B2 (agente v2) para hef062_derivative."""

import math

import pytest

from alvo import derivative


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: polinômio de grau 4 com coeficientes mistos
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: polinômio de grau 2
    assert derivative([1, 2, 3]) == [2, 6]


def test_c3_r1():
    # [R1/normal] Polinômio constante: derivada é zero, com o termo constante removido
    assert derivative([5]) == []


def test_c4_r1():
    # [R1/normal] Polinômio linear: derivada é o coeficiente de x
    assert derivative([7, 3]) == [3]


def test_c5_r1():
    # [R1/normal] Coeficiente de x é zero: o resultado contém zero na posição correspondente
    assert derivative([4, 0, 6]) == [0, 12]


def test_c6_r1():
    # [R1/normal] Todos os coeficientes zero, exceto o termo constante
    assert derivative([9, 0, 0, 0]) == [0, 0, 0]


def test_c7_r1():
    # [R1/normal] Coeficientes negativos são tratados corretamente
    assert derivative([0, -1, -2, -3]) == [-1, -4, -9]


def test_c8_r1():
    # [R1/normal] Coeficiente de termo constante negativo não influencia a derivada
    assert derivative([-8, 2, 5]) == [2, 10]


def test_c9_r1():
    # [R1/normal] Coeficientes de ponto flutuante
    assert derivative([1.5, 2.5, 0.5]) == [2.5, 1.0]


def test_c10_r1():
    # [R1/normal] Coeficientes grandes sem perda de precisão inteira
    assert derivative([0, 1000000, 1000000]) == [1000000, 2000000]


def test_c11_r1():
    # [R1/normal] Derivada de polinômio de grau alto mantém o comprimento n-1
    assert derivative([1, 1, 1, 1, 1, 1, 1]) == [1, 2, 3, 4, 5, 6]


def test_c12_r1():
    # [R1/normal] Coeficientes unitários: derivada é a sequência dos índices
    assert derivative([1, 1, 1]) == [1, 2]


def test_c13_r1():
    # [R1/normal] Derivada de polinômio com apenas o último coeficiente não nulo
    assert derivative([0, 0, 0, 1]) == [0, 0, 3]


def test_c14_r1():
    # [R1/normal] Polinômio com grau 1 e coeficiente angular negativo
    assert derivative([10, -4]) == [-4]


def test_c15_r1():
    # [R1/normal] Valores de ponto flutuante com resultado decimal exato
    assert derivative([0.0, 0.5, 0.25]) == [0.5, 0.5]


def test_c16_r1():
    # [R1/fronteira] Limite inferior de tamanho: lista de um único elemento produz lista vazia
    assert derivative([0]) == []


def test_c17_r1():
    # [R1/fronteira] Limite de tamanho: lista de dois elementos produz lista de um elemento
    assert derivative([2, 3]) == [3]


def test_c18_r1():
    # [R1/fronteira] Limite de valor: coeficiente de x igual a zero tem derivada zero
    assert derivative([5, 0]) == [0]


def test_c19_r1():
    # [R1/fronteira] Limite de valor: coeficiente 1 em x vira 1 na derivada
    assert derivative([0, 1]) == [1]


def test_c20_r1():
    # [R1/fronteira] Limite de valor: coeficiente 1 em x^2 gera termo 2
    assert derivative([0, 0, 1]) == [0, 2]


def test_c21_r1():
    # [R1/invalida] Lista vazia não representa polinômio: entrada inválida
    with pytest.raises(IndexError):
        derivative([])
