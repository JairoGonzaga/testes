"""Testes gerados pela condição B (agente) para hef142_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring [1,2,3]: índice 0 é múltiplo de 3 (1^2=1); índices 1 e 2 inalterados; soma = 6
    assert sum_squares([1, 2, 3]) == 6


def test_c2_r1():
    # [R1/fronteira] Lista vazia: nenhuma entrada processada, soma = 0
    assert sum_squares([]) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring [-1,-5,2,-1,-5]: índice 0 múltiplo de 3 -> (-1)^2=1; índice 1 e 2 inalterados (-5, 2); índice 3 múltiplo de 3 -> (-1)^2=1; índice 4 múltiplo de 4 e não de 3 -> (-5)^3=-125; soma =
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_c4_r1():
    # [R1/fronteira] Índice 0 é múltiplo de 3 e de 4; a regra do quadrado (múltiplo de 3) prevalece, logo 3^2=9
    assert sum_squares([3]) == 9


def test_c5_r1():
    # [R1/normal] Lista [0,0,0,0,2]: índice 0 e 3 são múltiplos de 3 (0^2=0); índice 4 múltiplo de 4 e não de 3 -> 2^3=8; soma = 8
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_c6_r1():
    # [R1/normal] Lista [2,7,11,4,9,6]: índices 0, 3 e 6 não existem para 6 posições exceto 0 e 3 (múltiplos de 3) -> 2^2=4 e 4^2=16; índice 4 múltiplo de 4 -> 9^3=729 ; índices 1, 2, 5 inalterados (7, 11, 6); soma = 4
    assert sum_squares([2, 7, 11, 4, 9, 6]) == 773


def test_c7_r1():
    # [R1/normal] Lista de um único elemento: índice 0 múltiplo de 3 -> 5^2=25
    assert sum_squares([5]) == 25
