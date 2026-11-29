"""Testes gerados pela condição B (agente) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena pela soma dos dígitos (em valor absoluto) e mantém a ordem original em empates
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_c2_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert order_by_points([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento retorna a mesma lista
    assert order_by_points([42]) == [42]


def test_c4_r1():
    # [R1/normal] Ordenação ascendente pela soma dos dígitos com números positivos distintos
    assert order_by_points([56, 12, 3, 100]) == [100, 12, 3, 56]


def test_c5_r1():
    # [R1/normal] Empate na soma dos dígitos preserva a ordem original dos índices
    assert order_by_points([21, 12, 3]) == [21, 12, 3]


def test_c6_r1():
    # [R1/normal] Empate entre números de sinais opostos preserva a ordem original (soma dos dígitos é igual)
    assert order_by_points([-5, 5, 2]) == [2, -5, 5]


def test_c7_r1():
    # [R1/normal] Todos os elementos com a mesma soma de dígitos mantêm a ordem original
    assert order_by_points([30, 3, 12, 21]) == [30, 3, 12, 21]


def test_c8_r1():
    # [R1/fronteira] Zero tem soma de dígitos 0 e deve vir primeiro
    assert order_by_points([7, 0, 3]) == [0, 3, 7]


def test_c9_r1():
    # [R1/normal] Lista com repetições: elementos iguais mantêm a ordem relativa
    assert order_by_points([2, 1, 2, 1]) == [1, 1, 2, 2]
