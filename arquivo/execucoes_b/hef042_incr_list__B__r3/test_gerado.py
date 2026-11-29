"""Testes gerados pela condição B (agente) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos simples é incrementada em 1 em cada elemento (exemplo da docstring)
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Lista com elementos repetidos, zero e valor grande é incrementada elemento a elemento (exemplo da docstring)
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_c3_r1():
    # [R1/fronteira] Lista vazia devolve lista vazia
    assert incr_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento é incrementada em 1
    assert incr_list([0]) == [1]


def test_c5_r1():
    # [R1/fronteira] Elementos negativos e zero são incrementados em 1 (-1 vira 0, 0 vira 1)
    assert incr_list([-1, 0, -5]) == [0, 1, -4]
