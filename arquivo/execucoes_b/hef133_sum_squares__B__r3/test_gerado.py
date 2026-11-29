"""Testes gerados pela condição B (agente) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: [1,2,3] -> arredonda para cima (ceil) e soma os quadrados: 1+4+9 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: [1,4,9] -> 1+16+81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: [1,3,5,7] -> 1+9+25+49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: [1.4,4.2,0] -> ceil gera [2,5,0]; 4+25+0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: [-2.4,1,1] -> ceil gera [-2,1,1]; 4+1+1 = 6, confirmando que o arredondamento é para o inteiro superior (ceiling) e não para zero
    assert sum_squares([-2.4, 1, 1]) == 6


def test_c6_r1():
    # [R1/fronteira] Lista vazia: soma de nenhum elemento é 0
    assert sum_squares([]) == 0


def test_c7_r1():
    # [R1/fronteira] Elemento único inteiro positivo: 3 -> 9
    assert sum_squares([3]) == 9


def test_c8_r1():
    # [R1/fronteira] Valor fracionário pequeno positivo 0.1 arredonda para 1 -> quadrado 1
    assert sum_squares([0.1]) == 1


def test_c9_r1():
    # [R1/fronteira] Valor fracionário negativo pequeno -0.1 arredonda para 0 (ceiling) -> quadrado 0
    assert sum_squares([-0.1]) == 0


def test_c10_r1():
    # [R1/fronteira] Inteiro já exato não é alterado pelo ceiling: [2.0] -> 4
    assert sum_squares([2.0]) == 4


def test_c11_r1():
    # [R1/fronteira] Zeros: [0,0] -> 0
    assert sum_squares([0, 0]) == 0
