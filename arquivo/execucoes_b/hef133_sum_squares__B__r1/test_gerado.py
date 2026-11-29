"""Testes gerados pela condição B (agente) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: [1,2,3] arredondados para cima (inteiros) e elevados ao quadrado somam 14
    assert sum_squares([1, 2, 3]) == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: [1,4,9] soma dos quadrados é 98
    assert sum_squares([1, 4, 9]) == 98


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: [1,3,5,7] soma dos quadrados é 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: [1.4,4.2,0] arredondados para cima viram [2,5,0], soma dos quadrados 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: [-2.4,1,1] arredondados para cima viram [-2,1,1], soma dos quadrados 6
    assert sum_squares([-2.4, 1, 1]) == 6


def test_c6_r1():
    # [R1/fronteira] Lista vazia: soma de nenhum quadrado é 0
    assert sum_squares([]) == 0


def test_c7_r1():
    # [R1/fronteira] Elemento único inteiro: arredondamento não altera o valor, resultado é o quadrado
    assert sum_squares([5]) == 25


def test_c8_r1():
    # [R1/fronteira] Valor fracionário pequeno positivo deve arredondar para cima (0.1 -> 1), resultado 1
    assert sum_squares([0.1]) == 1


def test_c9_r1():
    # [R1/fronteira] Valor negativo fracionário arredonda em direção ao teto (-0.5 -> 0), resultado 0
    assert sum_squares([-0.5]) == 0


def test_c10_r1():
    # [R1/fronteira] Apenas zeros: soma dos quadrados é 0
    assert sum_squares([0, 0, 0]) == 0


def test_c11_r1():
    # [R1/normal] Somente negativos inteiros: quadrados são positivos e somados
    assert sum_squares([-1, -2, -3]) == 14
