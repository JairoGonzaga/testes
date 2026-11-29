"""Testes gerados pela condição B (agente) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: [1,2,3] -> arredonda para cima (teto) e soma quadrados: 1+4+9 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: [1,4,9] -> 1+16+81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: [1,3,5,7] -> 1+9+25+49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com decimais: [1.4,4.2,0] -> teto [2,5,0] -> 4+25+0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_c5_r1():
    # [R1/normal] Exemplo da docstring com negativo: [-2.4,1,1] -> teto [-2,1,1] -> 4+1+1 = 6
    assert sum_squares([-2.4, 1, 1]) == 6


def test_c6_r1():
    # [R1/fronteira] Lista vazia: soma de nenhum elemento é 0
    assert sum_squares([]) == 0


def test_c7_r1():
    # [R1/fronteira] Elemento único inteiro positivo
    assert sum_squares([5]) == 25


def test_c8_r1():
    # [R1/fronteira] Valor decimal pequeno positivo arredonda para cima: 0.1 -> 1 -> 1
    assert sum_squares([0.1]) == 1


def test_c9_r1():
    # [R1/fronteira] Valor decimal pequeno negativo arredonda para cima (em direção a zero): -0.1 -> 0 -> 0
    assert sum_squares([-0.1]) == 0


def test_c10_r1():
    # [R1/fronteira] Zeros apenas: todos os quadrados são 0
    assert sum_squares([0, 0, 0]) == 0


def test_c11_r1():
    # [R1/fronteira] Inteiro exato não é alterado pelo teto: [2.0] -> 2 -> 4
    assert sum_squares([2.0]) == 4
