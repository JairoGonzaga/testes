"""Testes gerados pela condição B (agente) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de 3 elementos, pares em índices 0 e 2 já estão ordenados e permanecem iguais; índice ímpar 1 é preservado
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores pares (5, 3) são ordenados para (3, 5), enquanto índices ímpares (6, 4) permanecem na mesma posição
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/fronteira] Lista vazia: não há índices pares nem ímpares, o retorno deve ser uma lista vazia
    assert sort_even([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento: o único índice é par (0) e ordenar um elemento não altera a lista
    assert sort_even([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos em ordem decrescente: apenas o índice 0 é par, portanto a lista não muda
    assert sort_even([9, 4]) == [9, 4]


def test_c6_r1():
    # [R1/normal] Lista com quantidade ímpar de elementos pares fora de ordem: os valores nos índices pares (8, 2, 6, 1, 5) devem ser ordenados mantendo os índices ímpares (0, 0) no lugar
    assert sort_even([8, 0, 2, 0, 6, 0, 1, 0, 5]) == [1, 0, 2, 0, 5, 0, 6, 0, 8]


def test_c7_r1():
    # [R1/normal] Valores em índices ímpares são preservados mesmo que sejam menores que os valores pares; apenas os índices pares são ordenados entre si
    assert sort_even([10, 1, 3, 2]) == [3, 1, 10, 2]


def test_c8_r1():
    # [R1/normal] Valores repetidos nos índices pares: a ordenação deve manter a multiplicidade dos valores
    assert sort_even([4, 9, 4, 9, 1]) == [1, 9, 4, 9, 4]


def test_c9_r1():
    # [R1/normal] Valores negativos nos índices pares devem ser ordenados corretamente pela ordem numérica
    assert sort_even([3, 0, -5, 0, 0]) == [-5, 0, 3, 0, 0]
