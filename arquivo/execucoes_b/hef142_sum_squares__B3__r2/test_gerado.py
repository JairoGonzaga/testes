"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef142_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista com um único índice múltiplo de 3 (índice 0) e demais índices fora de 3 e 4
    r = sum_squares([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c2_r1():
    # [R1/normal] Lista vazia deve retornar soma zero
    r = sum_squares([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com inteiros negativos, índices 0 e 3 elevados ao quadrado e cubo
    r = sum_squares([-1, -5, 2, -1, -5])
    assert type(r).__name__ == 'int'
    assert r == -126


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0, múltiplo de 3): deve ser elevado ao quadrado
    r = sum_squares([3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento zero
    r = sum_squares([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Índice 1 não é múltiplo de 3 nem de 4: valor deve permanecer inalterado
    r = sum_squares([0, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c7_r1():
    # [R1/normal] Índice 2 não é múltiplo de 3 nem de 4: valor deve permanecer inalterado
    r = sum_squares([0, 0, 5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/fronteira] Índice 3 é múltiplo de 3 (quadrado), não de 4; primeiro caso em que o índice 3 é afetado
    r = sum_squares([0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c9_r1():
    # [R1/fronteira] Índice 4 é múltiplo de 4 e não de 3: deve ser elevado ao cubo
    r = sum_squares([0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c10_r1():
    # [R1/fronteira] Índice 12 é múltiplo de 3 e de 4: deve prevalecer a regra do quadrado (não cubo)
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/fronteira] Índice 11 (imediatamente anterior a 12) não é múltiplo de 3 nem de 4: valor inalterado
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/fronteira] Índice 8 é múltiplo de 4 e não de 3: deve ser elevado ao cubo
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c13_r1():
    # [R1/normal] Índice 6 é múltiplo de 3 (quadrado) e não de 4
    r = sum_squares([0, 0, 0, 0, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/normal] Índice 9 é múltiplo de 3 (quadrado) e não de 4
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c15_r1():
    # [R1/normal] Valores grandes em índice múltiplo de 3 e índice múltiplo de 4 para verificar sinal do quadrado e cubo
    r = sum_squares([-2, 1, 1, -3, 1, 1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c16_r1():
    # [R1/normal] Lista somente com zeros: soma deve ser zero
    r = sum_squares([0, 0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Todos os elementos iguais a 1: resultado é contagem dos índices afetados mais os demais valores
    r = sum_squares([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c18_r1():
    # [R1/normal] Lista de tamanho 2 com negativos: apenas índice 0 é afetado
    r = sum_squares([-4, -6])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c19_r1():
    # [R1/normal] Lista com apenas um elemento negativo no índice 0
    r = sum_squares([-2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c20_r1():
    # [R1/normal] Índice 5 não é múltiplo de 3 nem de 4: valor inalterado mesmo com índice maior
    r = sum_squares([0, 0, 0, 0, 0, 9])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c21_r1():
    # [R1/normal] Índice 7 não é múltiplo de 3 nem de 4 em lista mais longa
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c22_r1():
    # [R1/normal] Lista mista com vários índices de cada categoria (3, 4, 6, 8, 12 e demais)
    r = sum_squares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])
    assert type(r).__name__ == 'int'
    assert r == 1231
