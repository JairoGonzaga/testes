"""Testes gerados pela condição B (agente) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena pela soma dos dígitos (absoluta) e preserva a ordem original em empates
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_c2_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert order_by_points([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento retorna a mesma lista
    assert order_by_points([7]) == [7]


def test_c4_r1():
    # [R1/normal] Ordenação crescente pela soma dos dígitos com valores positivos distintos
    assert order_by_points([56, 12, 3, 100]) == [100, 12, 3, 56]


def test_c5_r1():
    # [R1/normal] Empates de soma dos dígitos mantêm a ordem de índice original
    assert order_by_points([21, 12, 30, 3]) == [21, 12, 30, 3]


def test_c6_r1():
    # [R1/normal] Números negativos são avaliados pela soma dos dígitos de seu valor absoluto
    assert order_by_points([-5, 4, -3]) == [-3, 4, -5]


def test_c7_r1():
    # [R1/normal] Zero tem soma de dígitos 0 e fica na primeira posição
    assert order_by_points([5, 0, 1]) == [0, 1, 5]


def test_c8_r1():
    # [R1/normal] Lista com todos os elementos de mesma soma mantém a ordem original
    assert order_by_points([10, 1, 100, -1]) == [10, 1, 100, -1]


def test_c9_r1():
    # [R1/normal] Elementos repetidos são preservados e ordenados pela soma dos dígitos
    assert order_by_points([3, 1, 3, 2]) == [1, 2, 3, 3]
