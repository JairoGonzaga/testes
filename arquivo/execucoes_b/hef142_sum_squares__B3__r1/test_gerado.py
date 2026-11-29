"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef142_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de 3 elementos, apenas índice 0 é múltiplo de 3 (quadrado)
    r = sum_squares([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c2_r1():
    # [R1/normal] Lista vazia deve retornar 0
    r = sum_squares([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com negativos
    r = sum_squares([-1, -5, 2, -1, -5])
    assert type(r).__name__ == 'int'
    assert r == -126


def test_c4_r1():
    # [R1/normal] Lista com um único elemento (índice 0 múltiplo de 3 e não de 4? 0 é múltiplo de ambos; aplica quadrado)
    r = sum_squares([5])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c5_r1():
    # [R1/normal] Índice 1 e 2 não são múltiplos de 3 nem 4: valores inalterados
    r = sum_squares([0, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c6_r1():
    # [R1/fronteira] Índice 3 é múltiplo de 3 (quadrado), sem ser múltiplo de 4
    r = sum_squares([0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/fronteira] Índice 4 é múltiplo de 4 e não de 3 (cubo), posição 4 em lista de 5
    r = sum_squares([0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c8_r1():
    # [R1/fronteira] Índice 8 é múltiplo de 4 e não de 3 (cubo); índice 7 não é múltiplo de nenhum
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 17


def test_c9_r1():
    # [R1/fronteira] Índice 12 é múltiplo de 3 e de 4: deve ser elevado ao quadrado, não ao cubo
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c10_r1():
    # [R1/fronteira] Índice 2 (logo antes de 3) não é múltiplo de 3 nem 4: não alterado
    r = sum_squares([0, 0, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c11_r1():
    # [R1/fronteira] Índice 5 (logo após 4) não é múltiplo de 3 nem 4: não alterado
    r = sum_squares([0, 0, 0, 0, 0, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c12_r1():
    # [R1/normal] Valor zero em posições múltiplas não altera soma
    r = sum_squares([0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Todos os elementos com índice múltiplo de 3 ou 4 em lista pequena de inteiros positivos
    r = sum_squares([2, 2, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c14_r1():
    # [R1/normal] Elemento negativo no índice 0 é elevado ao quadrado (resultado positivo)
    r = sum_squares([-3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c15_r1():
    # [R1/normal] Elemento negativo no índice 4 é elevado ao cubo (resultado negativo)
    r = sum_squares([0, 0, 0, 0, -2])
    assert type(r).__name__ == 'int'
    assert r == -8


def test_c16_r1():
    # [R1/normal] Lista com 2 elementos: apenas índice 0 é afetado
    r = sum_squares([4, 9])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c17_r1():
    # [R1/normal] Lista com índices 0 a 6 misturando todas as categorias
    r = sum_squares([1, 1, 1, 1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c18_r1():
    # [R1/normal] Valores grandes porém pequenos o suficiente para conferência manual
    r = sum_squares([10, 1, 1, 10])
    assert type(r).__name__ == 'int'
    assert r == 202


def test_c19_r1():
    # [R1/normal] Lista de um elemento zero
    r = sum_squares([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] Soma mista de quadrados, cubos e valores inalterados
    r = sum_squares([2, 3, 4, 5, 6, 7, 8])
    assert type(r).__name__ == 'int'
    assert r == 323


def test_c21_r1():
    # [R1/normal] Lista de tamanho 13 cobrindo índices 3, 4, 6, 8, 9, 12
    r = sum_squares([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c22_r1():
    # [R1/fronteira] Índice 6 é múltiplo de 3 e não de 4: quadrado
    r = sum_squares([0, 0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 2
