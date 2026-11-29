"""Testes gerados pela condição B (agente) para hef008_sum_product."""

import math

import pytest

from alvo import sum_product


def test_c1_r1():
    # [R1/fronteira] Lista vazia: soma deve ser 0 e produto deve ser 1 (valores neutros)
    assert sum_product([]) == [0, 1]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma e produto de inteiros positivos [1, 2, 3, 4]
    assert sum_product([1, 2, 3, 4]) == [10, 24]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento: soma e produto são o próprio elemento
    assert sum_product([7]) == [7, 7]


def test_c4_r1():
    # [R1/normal] Lista com zero: produto deve ser 0 e soma não afetada pelo zero
    assert sum_product([0, 5, 3]) == [8, 0]


def test_c5_r1():
    # [R1/normal] Lista com números negativos: soma e produto com sinais corretos
    assert sum_product([-1, -2, 3]) == [0, 6]


def test_c6_r1():
    # [R1/normal] Lista com número ímpar de negativos resulta em produto negativo
    assert sum_product([-2, 3, 4]) == [5, -24]


def test_c7_r1():
    # [R1/fronteira] Lista de um único zero: soma 0 e produto 0
    assert sum_product([0]) == [0, 0]


def test_c8_r1():
    # [R1/normal] Lista de inteiros grandes: soma e produto sem perda de precisão
    assert sum_product([1000000000000000, 1000000000000000]) == (2*10**15, 10**30)


def test_c9_r1():
    # [R1/normal] Elementos repetidos são somados e multiplicados individualmente
    assert sum_product([2, 2, 2]) == [6, 8]
