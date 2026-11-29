"""Testes gerados pela condição B (agente) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos simples: cada elemento deve ser incrementado em 1, conforme o primeiro exemplo da docstring.
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Lista com elementos repetidos, zero e valor maior, conforme o segundo exemplo da docstring.
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_c3_r1():
    # [R1/fronteira] Lista vazia: não há elementos a incrementar, portanto o retorno deve ser uma lista vazia.
    assert incr_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento: deve retornar a lista com esse elemento incrementado em 1.
    assert incr_list([0]) == [1]


def test_c5_r1():
    # [R1/fronteira] Elementos negativos e o limite em que o incremento de -1 resulta em 0: cada elemento deve ser incrementado em 1.
    assert incr_list([-1, -5, 0]) == [0, -4, 1]
