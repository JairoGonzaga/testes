"""Testes gerados pela condição B (agente) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Lista de três elementos: índices pares (0 e 2) já estão ordenados e o índice ímpar permanece igual
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores nos índices pares (5, 3) são ordenados, índices ímpares (6, 4) são mantidos
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia
    assert sort_even([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento: não há alteração
    assert sort_even([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas o índice par 0 existe, nada muda
    assert sort_even([9, 1]) == [9, 1]


def test_c6_r1():
    # [R1/normal] Índices pares fora de ordem em lista maior: apenas as posições pares são reordenadas e as ímpares permanecem nas mesmas posições
    assert sort_even([8, 7, 4, 9, 2, 5, 6, 1]) == [2, 7, 4, 9, 6, 5, 8, 1]


def test_c7_r1():
    # [R1/normal] Lista com valores repetidos nos índices pares: a ordenação mantém os repetidos e os ímpares permanecem
    assert sort_even([3, 0, 3, 0, 1, 0]) == [1, 0, 3, 0, 3, 0]


def test_c8_r1():
    # [R1/normal] Valores negativos nos índices pares são ordenados corretamente
    assert sort_even([-1, 4, -5, 2, 0, 6]) == [-5, 4, -1, 2, 0, 6]
