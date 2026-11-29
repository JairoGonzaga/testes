"""Testes gerados pela condição B (agente) para hef034_unique."""

import math

import pytest

from alvo import unique


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove duplicatas e ordena os elementos
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_c2_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert unique([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento retorna a própria lista
    assert unique([7]) == [7]


def test_c4_r1():
    # [R1/normal] Lista sem duplicatas já ordenada permanece igual
    assert unique([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c5_r1():
    # [R1/normal] Lista sem duplicatas em ordem inversa é ordenada crescentemente
    assert unique([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_c6_r1():
    # [R1/normal] Lista com todos os elementos iguais retorna um único elemento
    assert unique([6, 6, 6, 6]) == [6]


def test_c7_r1():
    # [R1/normal] Números negativos são tratados como os positivos, com ordenação correta
    assert unique([-3, 2, -3, 0, 2, -10]) == [-10, -3, 0, 2]


def test_c8_r1():
    # [R1/normal] Strings são deduplicadas e ordenadas lexicograficamente
    assert unique(['b', 'a', 'b', 'c', 'a']) == ['a', 'b', 'c']
