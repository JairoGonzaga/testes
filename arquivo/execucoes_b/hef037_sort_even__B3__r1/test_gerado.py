"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com lista de 3 elementos, já ordenada nas posições pares
    r = sort_even([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: posições pares [5,3] são reordenadas para [3,5], ímpares preservadas
    r = sort_even([5, 6, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/normal] Lista de 5 elementos com valores pares desordenados nas posições pares
    r = sort_even([9, 1, 4, 7, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 4, 7, 9]


def test_c4_r1():
    # [R1/normal] Posições ímpares com valores grandes e pequenos devem permanecer inalteradas
    r = sort_even([3, 100, 1, -50, 2, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 100, 2, -50, 3, 0]


def test_c5_r1():
    # [R1/normal] Lista com valores repetidos nas posições pares
    r = sort_even([4, 1, 4, 2, 1, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 4, 2, 4, 3]


def test_c6_r1():
    # [R1/normal] Lista com números negativos nas posições pares
    r = sort_even([-1, 8, -5, 3, -9, 2])
    assert type(r).__name__ == 'list'
    assert r == [-9, 8, -5, 3, -1, 2]


def test_c7_r1():
    # [R1/normal] Posições pares já em ordem decrescente, deve ordenar crescentemente
    r = sort_even([7, 0, 5, 0, 3, 0])
    assert type(r).__name__ == 'list'
    assert r == [3, 0, 5, 0, 7, 0]


def test_c8_r1():
    # [R1/normal] Lista com zeros nas posições pares e ímpares
    r = sort_even([0, 0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0, 0]


def test_c9_r1():
    # [R1/normal] Lista de tamanho par com posições pares em ordem inversa
    r = sort_even([6, 2, 4, 1, 2, 5])
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 4, 1, 6, 5]


def test_c10_r1():
    # [R1/normal] Lista com elementos de ponto flutuante nas posições pares
    r = sort_even([2.5, 1.0, 0.5, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 1.0, 2.5, 3.0], rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento (apenas posição par 0)
    r = sort_even([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos, valores pares invertidos
    r = sort_even([8, 3])
    assert type(r).__name__ == 'list'
    assert r == [8, 3]


def test_c13_r1():
    # [R1/fronteira] Lista vazia: nenhuma posição par nem ímpar
    r = sort_even([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Lista com três elementos, ordenação apenas entre índices 0 e 2
    r = sort_even([3, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 3]


def test_c15_r1():
    # [R1/fronteira] Lista com dois elementos já ordenados nas posições pares
    r = sort_even([1, 9])
    assert type(r).__name__ == 'list'
    assert r == [1, 9]


def test_c16_r1():
    # [R1/fronteira] Lista de tamanho ímpar com último índice par desordenado
    r = sort_even([5, 0, 1, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 1, 0, 5]


def test_c17_r1():
    # [R1/normal] Lista com inteiros grandes nas posições pares
    r = sort_even([1000, 1, 10, 2, 100])
    assert type(r).__name__ == 'list'
    assert r == [10, 1, 100, 2, 1000]


def test_c18_r1():
    # [R1/normal] Lista de strings nas posições pares (ordenação lexicográfica)
    r = sort_even(['c', 'x', 'a', 'y', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'x', 'b', 'y', 'c']


def test_c19_r1():
    # [R1/normal] Lista com mistura de valores positivos e negativos nas posições pares
    r = sort_even([3, -2, -7, 4, 0, 5, 1])
    assert type(r).__name__ == 'list'
    assert r == [-7, -2, 0, 4, 1, 5, 3]
