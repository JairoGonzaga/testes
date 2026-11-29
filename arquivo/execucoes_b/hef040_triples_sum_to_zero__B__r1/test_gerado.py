"""Testes gerados pela condição B (agente) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista sem nenhum trio de elementos distintos somando zero (exemplo 1 da docstring)
    assert triples_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Lista com trio distinto [1, 3, -2] somando zero (exemplo 2 da docstring)
    assert triples_sum_to_zero([1, 3, -2, 1]) == True


def test_c3_r1():
    # [R1/normal] Lista de inteiros positivos, sem trio somando zero (exemplo 3 da docstring)
    assert triples_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Lista com trio [2, -5, 3] somando zero entre outros elementos (exemplo 4 da docstring)
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento não há três elementos distintos, retorna False (exemplo 5 da docstring)
    assert triples_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui três elementos distintos, retorna False
    assert triples_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Lista com exatamente dois elementos não possui três elementos distintos, retorna False
    assert triples_sum_to_zero([1, -1]) == False


def test_c8_r1():
    # [R1/fronteira] Trio composto apenas por zeros [0, 0, 0] soma zero mas os elementos não são distintos, retorna False
    assert triples_sum_to_zero([0, 0, 0]) == False


def test_c9_r1():
    # [R1/fronteira] Três elementos exatamente distintos somando zero no menor caso possível [-1, 0, 1], retorna True
    assert triples_sum_to_zero([-1, 0, 1]) == True


def test_c10_r1():
    # [R1/fronteira] Valor 0 repetido não forma trio distinto: [0, 0, 1, 2] não possui trio distinto somando zero, retorna False
    assert triples_sum_to_zero([0, 0, 1, 2]) == False


def test_c11_r1():
    # [R1/normal] Lista somente com negativos, sem trio distinto somando zero, retorna False
    assert triples_sum_to_zero([-1, -2, -3]) == False


def test_c12_r1():
    # [R1/normal] Lista com trio distinto somando zero em posições não consecutivas, retorna True
    assert triples_sum_to_zero([5, 10, -3, 7, -15, 8]) == True
