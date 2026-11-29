"""Testes gerados pela condição B (agente) para hef034_unique."""

import math

import pytest

from alvo import unique


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove duplicatas e ordena os elementos
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_c2_r1():
    # [R1/normal] Lista já única e ordenada permanece inalterada
    assert unique([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Lista única fora de ordem é apenas ordenada
    assert unique([4, 1, 3, 2]) == [1, 2, 3, 4]


def test_c4_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert unique([]) == []


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento retorna esse elemento
    assert unique([7]) == [7]


def test_c6_r1():
    # [R1/fronteira] Todos os elementos iguais resultam em um único elemento
    assert unique([2, 2, 2, 2]) == [2]


def test_c7_r1():
    # [R1/normal] Elementos negativos são deduplicados e ordenados corretamente
    assert unique([-3, 1, -3, 0, 1, -10]) == [-10, -3, 0, 1]


def test_c8_r1():
    # [R1/normal] Strings são deduplicadas e ordenadas lexicograficamente
    assert unique(['b', 'a', 'c', 'a', 'b']) == ['a', 'b', 'c']
