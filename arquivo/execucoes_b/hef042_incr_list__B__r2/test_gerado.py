"""Testes gerados pela condição B (agente) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Incrementa cada elemento de uma lista de inteiros positivos pequenos, conforme o primeiro exemplo da docstring
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Incrementa cada elemento de uma lista com valores repetidos, zero e um valor maior, conforme o segundo exemplo da docstring
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_c3_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia, pois não há elementos a incrementar
    assert incr_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento zero deve retornar lista com o elemento 1
    assert incr_list([0]) == [1]


def test_c5_r1():
    # [R1/fronteira] Incremento de inteiros negativos, incluindo o -1 que deve resultar em 0
    assert incr_list([-1, -5, -2]) == [0, -4, -1]


def test_c6_r1():
    # [R1/fronteira] Incremento de um inteiro muito grande, verificando que a soma de 1 é exata
    assert incr_list([10**30]) == [10**30 + 1]
