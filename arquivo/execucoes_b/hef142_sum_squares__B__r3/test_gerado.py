"""Testes gerados pela condição B (agente) para hef142_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista [1,2,3]; índice 0 (múltiplo de 3) é elevado ao quadrado, índice 1 e 2 permanecem; soma = 1 + 2 + 9 = 6
    assert sum_squares([1, 2, 3]) == 6


def test_c2_r1():
    # [R1/fronteira] Lista vazia: nenhuma entrada, soma resulta em 0
    assert sum_squares([]) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com negativos: índices 0 e 3 são múltiplos de 3 (quadrado), índice 4 é múltiplo de 4 e não de 3 (cubo), índices 1 e 2 mantidos; (-1)^2 + (-5) + 2 + (-1)^2 + (-5)^3 = 1 - 5 + 2 + 1
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_c4_r1():
    # [R1/normal] Índice 0 é múltiplo de 3 e de 4 simultaneamente; a regra de cubo só se aplica a múltiplos de 4 que NÃO são múltiplos de 3, logo deve ser elevado ao quadrado: 3^2 = 9
    assert sum_squares([3]) == 9


def test_c5_r1():
    # [R1/fronteira] Índice 4 é múltiplo de 4 e não de 3: deve ser cubado. Lista de 5 zeros com valor 2 na posição 4: apenas a posição 4 contribui, 2^3 = 8
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_c6_r1():
    # [R1/fronteira] Índice 3 é múltiplo de 3 (quadrado, não cubo): valor 2 na posição 3 contribui 2^2 = 4
    assert sum_squares([0, 0, 0, 2]) == 4


def test_c7_r1():
    # [R1/normal] Índices que não são múltiplos de 3 nem de 4 (1, 2, 5) não são alterados; lista [0,7,8,0,0,9] com índices 0 e 3 zerados: contribuição apenas de 7+8+9 = 24 no índice 1,2,5 mais quadrados nos índices 0 e
    assert sum_squares([0, 7, 8, 0, 0, 9]) == 24


def test_c8_r1():
    # [R1/normal] Lista com um único elemento negativo na posição 0 (múltiplo de 3): (-4)^2 = 16
    assert sum_squares([-4]) == 16


def test_c9_r1():
    # [R1/normal] Elementos fora de índices múltiplos de 3 ou 4 não são alterados: lista [1,10,100] somente índice 0 é elevado ao quadrado (1), índices 1 e 2 mantidos (10 e 100): total 111
    assert sum_squares([1, 10, 100]) == 111
