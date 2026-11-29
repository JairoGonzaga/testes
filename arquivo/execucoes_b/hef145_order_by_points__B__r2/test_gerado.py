"""Testes gerados pela condição B (agente) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena pela soma dos dígitos (absolutos) e mantém a ordem original em empates
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_c2_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert order_by_points([]) == []


def test_c3_r1():
    # [R1/normal] Lista com um único elemento retorna a mesma lista
    assert order_by_points([7]) == [7]


def test_c4_r1():
    # [R1/normal] Números positivos ordenados pela soma de seus dígitos
    assert order_by_points([56, 12, 3, 101]) == [3, 12, 101, 56]


def test_c5_r1():
    # [R1/normal] Empate na soma dos dígitos preserva a ordem de índice original (estabilidade)
    assert order_by_points([21, 12, 30, 3]) == [12, 21, 30, 3]


def test_c6_r1():
    # [R1/normal] Números negativos usam a soma dos dígitos do valor absoluto e empates mantêm a ordem original
    assert order_by_points([-10, 1, -1, 10]) == [-10, 1, -1, 10]


def test_c7_r1():
    # [R1/normal] Zero tem soma de dígitos 0 e vem primeiro
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_c8_r1():
    # [R1/normal] Todos os elementos com a mesma soma de dígitos mantêm a ordem original
    assert order_by_points([3, 12, 21, -30]) == [3, 12, 21, -30]


def test_c9_r1():
    # [R1/normal] Duplicatas são preservadas e ordenadas pela soma dos dígitos
    assert order_by_points([2, 1, 2, 1]) == [1, 1, 2, 2]
