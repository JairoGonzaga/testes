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
    # [R1/fronteira] Lista vazia deve retornar 0
    r = sum_squares([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com negativos
    r = sum_squares([-1, -5, 2, -1, -5])
    assert type(r).__name__ == 'int'
    assert r == -126


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento: índice 0 é múltiplo de 3 (quadrado)
    r = sum_squares([4])
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento negativo, índice 0 (quadrado)
    r = sum_squares([-3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c6_r1():
    # [R1/fronteira] Índice 1 (não múltiplo de 3 nem 4) não deve ser alterado
    r = sum_squares([0, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c7_r1():
    # [R1/fronteira] Índice 2 (não múltiplo de 3 nem 4) não deve ser alterado
    r = sum_squares([0, 0, 5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/fronteira] Índice 3 é múltiplo de 3 (quadrado), próximo ao limite entre 2 e 4
    r = sum_squares([0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c9_r1():
    # [R1/fronteira] Índice 4 é múltiplo de 4 e não de 3 (cubo), limite 3/4
    r = sum_squares([0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c10_r1():
    # [R1/fronteira] Índice 5 não é múltiplo de 3 nem 4 (sem alteração), logo após o cubo
    r = sum_squares([0, 0, 0, 0, 0, 9])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c11_r1():
    # [R1/fronteira] Índice 6 é múltiplo de 3 e não de 4: quadrado (não cubo), mesmo sendo par
    r = sum_squares([0, 0, 0, 0, 0, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c12_r1():
    # [R1/fronteira] Índice 12 é múltiplo de 3 e de 4: aplica apenas quadrado (regra de exclusão)
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c13_r1():
    # [R1/fronteira] Índice 8 é múltiplo de 4 e não de 3: cubo
    r = sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c14_r1():
    # [R1/normal] Zeros em todas as posições devem resultar em soma 0
    r = sum_squares([0, 0, 0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] Valor 1 em índice múltiplo de 3 e de 4 não muda pelo quadrado nem pelo cubo
    r = sum_squares([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c16_r1():
    # [R1/normal] Lista de 4 elementos todos iguais a 2, verificando combinação de quadrado (índice 0 e 3) e cubo (índice 4 inexistente aqui)
    r = sum_squares([2, 2, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c17_r1():
    # [R1/normal] Lista mista com valores grandes em índices de cada categoria
    r = sum_squares([10, 20, 30, 40, 50, 60, 70, 80])
    assert type(r).__name__ == 'int'
    assert r == 131790


def test_c18_r1():
    # [R1/normal] Lista com apenas índices não múltiplos de 3 ou 4 (1 e 2) não deve alterar valores
    r = sum_squares([0, 9, 9])
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c19_r1():
    # [R1/normal] Soma com cancelamento de sinais, cubo de negativo preserva sinal
    r = sum_squares([0, 0, 0, -2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c20_r1():
    # [R1/normal] Lista longa de 13 elementos com valores pequenos variados
    r = sum_squares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])
    assert type(r).__name__ == 'int'
    assert r == 1231


def test_c22_r1():
    # [R1/normal] Lista de um único elemento zero
    r = sum_squares([0])
    assert type(r).__name__ == 'int'
    assert r == 0
