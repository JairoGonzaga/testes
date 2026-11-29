"""Testes gerados pela condição B (agente) para hef121_solution."""

import math

import pytest

from alvo import solution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos ímpares em posições pares (índices 0 e 2) de [5, 8, 7, 1] = 5 + 7 = 12
    assert solution([5, 8, 7, 1]) == 12


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos ímpares em posições pares de [3, 3, 3, 3, 3] = 3 + 3 + 3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: [30, 13, 24, 321] não possui ímpares em posições pares (13 e 321 estão em posições ímpares), retorno 0
    assert solution([30, 13, 24, 321]) == 0


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento ímpar (posição 0, par) deve ser somado
    assert solution([7]) == 7


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento par (posição 0) não contribui para a soma
    assert solution([4]) == 0


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos ímpares: apenas o da posição 0 é somado, o da posição 1 é ignorado
    assert solution([1, 9]) == 1


def test_c7_r1():
    # [R1/normal] Todos os elementos pares: nenhum ímpar em posição par, retorno 0
    assert solution([2, 4, 6, 8]) == 0


def test_c8_r1():
    # [R1/normal] Ímpares apenas em posições ímpares: retorno 0
    assert solution([2, 5, 4, 7, 6, 9]) == 0


def test_c9_r1():
    # [R1/normal] Números negativos ímpares em posições pares são somados (-3 + -5 = -8)
    assert solution([-3, 2, -5, 4]) == -8


def test_c10_r1():
    # [R1/normal] Mistura de positivos e negativos ímpares em posições pares: 5 + (-7) = -2
    assert solution([5, 0, -7, 0]) == -2


def test_c11_r1():
    # [R1/normal] Zero em posição par não é ímpar e não altera a soma
    assert solution([0, 1, 0, 1]) == 0


def test_c12_r1():
    # [R1/normal] Valores grandes ímpares em posições pares são somados corretamente
    assert solution([1001, 2, 999]) == 2000
