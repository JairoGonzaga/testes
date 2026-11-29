"""Testes gerados pela condição B (agente) para hef121_solution."""

import math

import pytest

from alvo import solution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos ímpares em posições pares (índices 0 e 2) de [5, 8, 7, 1] -> 5 + 7 = 12
    assert solution([5, 8, 7, 1]) == 12


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos são ímpares e estão em posições pares nos índices 0, 2 e 4 -> 3 + 3 + 3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum elemento ímpar está em posição par ([30, 13, 24, 321] -> 13 e 321 estão em posições ímpares) -> 0
    assert solution([30, 13, 24, 321]) == 0


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento ímpar, que está na posição 0 (par) -> o próprio valor
    assert solution([7]) == 7


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento par, na posição 0 -> nenhum ímpar em posição par -> 0
    assert solution([4]) == 0


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos, ambos ímpares: apenas o de índice 0 conta -> 1
    assert solution([1, 9]) == 1


def test_c7_r1():
    # [R1/fronteira] Lista com elementos pares e ímpares alternados, ímpar apenas em posição par (índice 0) -> 5
    assert solution([5, 2]) == 5


def test_c8_r1():
    # [R1/normal] Números negativos ímpares em posições pares devem ser somados -> -3 + -5 = -8
    assert solution([-3, 2, -5, 4]) == -8


def test_c9_r1():
    # [R1/normal] Zero é par, não deve ser somado mesmo em posição par; índices pares contendo zeros resultam em 0
    assert solution([0, 1, 0, 1]) == 0


def test_c10_r1():
    # [R1/normal] Lista de comprimento par com ímpares apenas em posições ímpares -> 0
    assert solution([2, 1, 4, 3]) == 0
