"""Testes gerados pela condição B (agente) para hef121_solution."""

import math

import pytest

from alvo import solution


def test_c1_r1():
    # [R1/normal] Lista mista: soma dos ímpares em posições pares (índices 0 e 2): 5 + 7 = 12
    assert solution([5, 8, 7, 1]) == 12


def test_c2_r1():
    # [R1/normal] Todos ímpares: posições pares 0,2,4 somam 3+3+3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_c3_r1():
    # [R1/normal] Ímpares só em posições ímpares, nenhum em posição par: retorno 0
    assert solution([30, 13, 24, 321]) == 0


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento ímpar, na posição 0 (par): retorna o próprio valor
    assert solution([7]) == 7


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento par: nenhum ímpar em posição par, retorno 0
    assert solution([4]) == 0


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos, apenas o da posição 0 ímpar: retorno 1
    assert solution([1, 2]) == 1


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos, apenas o da posição 1 ímpar (posição ímpar, ignorado): retorno 0
    assert solution([2, 1]) == 0


def test_c8_r1():
    # [R1/normal] Números negativos ímpares em posições pares: -3 + -5 = -8
    assert solution([-3, 2, -5, 4]) == -8


def test_c9_r1():
    # [R1/normal] Zeros e pares em todas as posições: retorno 0
    assert solution([0, 0, 0, 0]) == 0


def test_c10_r1():
    # [R1/normal] Ímpar em posição par ímpar-valorado 1 e demais posições pares com ímpares ignorados nas posições ímpares: 1 + 9 = 10
    assert solution([1, 9, 9, 9, 9]) == 10
