"""Testes gerados pela condição B (agente) para hef142_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista [1,2,3]; índice 0 é múltiplo de 3 (1^2=1), índices 1 e 2 não são múltiplos de 3 nem de 4 (sem alteração); soma = 1+2+3 = 6
    assert sum_squares([1, 2, 3]) == 6


def test_c2_r1():
    # [R1/fronteira] Lista vazia: nenhuma entrada a processar, soma é 0
    assert sum_squares([]) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com negativos: [-1,-5,2,-1,-5]; índice 0 -> (-1)^2=1; índice 3 (múltiplo de 3, não de 4... índice 3 é múltiplo de 3) -> (-1)^2=1; índice 4 é múltiplo de 4 e não de 3 -> (-5)^3=-12
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_c4_r1():
    # [R1/fronteira] Índice 0 é múltiplo de 3 e de 4 simultaneamente; a regra de elevar ao quadrado (múltiplo de 3) prevalece, pois cubo só se aplica a múltiplos de 4 que não são múltiplos de 3. Lista [2]: 2^2=4
    assert sum_squares([2]) == 4


def test_c5_r1():
    # [R1/normal] Índice 4 (múltiplo de 4, não de 3) é cubado; demais índices (1,2,3) não são alterados exceto o índice 3, que é múltiplo de 3 e é elevado ao quadrado. Lista [0,0,0,0,2]: índice 3 -> 0^2=0; índice 4 ->
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_c6_r1():
    # [R1/normal] Índice 6 é múltiplo de 3 (não de 4): elevado ao quadrado; índice 8 é múltiplo de 4 e de não-3... 8 não é múltiplo de 3, logo cubado. Lista de 9 zeros exceto posições 6 e 8 iguais a 2: 2^2 + 2^3 = 4 +
    assert sum_squares([0, 0, 0, 0, 0, 0, 2, 0, 2]) == 12


def test_c7_r1():
    # [R1/normal] Entradas que não são múltiplos de 3 nem de 4 não são alteradas: índices 1,2,5 mantêm valores; lista [10,20,30,40,50,60]: índice 0 (10^2=100), índice 3 (40^2=1600), índice 4 (50^3=125000), índice 5 (60
    assert sum_squares([10, 20, 30, 40, 50, 60]) == 126810
