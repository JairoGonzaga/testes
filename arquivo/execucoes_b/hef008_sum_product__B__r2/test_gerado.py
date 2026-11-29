"""Testes gerados pela condição B (agente) para hef008_sum_product."""

import math

import pytest

from alvo import sum_product


def test_c1_r1():
    # [R1/fronteira] Lista vazia: soma deve ser 0 e produto deve ser 1 (valores neutros)
    assert sum_product([]) == [0, 1]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma e produto de [1, 2, 3, 4]
    assert sum_product([1, 2, 3, 4]) == [10, 24]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento: soma e produto são o próprio elemento
    assert sum_product([7]) == [7, 7]


def test_c4_r1():
    # [R1/normal] Lista com zero: produto deve ser 0 e soma não afetada pelo zero
    assert sum_product([0, 5, 3]) == [8, 0]


def test_c5_r1():
    # [R1/normal] Números negativos: soma e produto com sinais corretos
    assert sum_product([-1, -2, 3]) == [0, 6]


def test_c6_r1():
    # [R1/normal] Número ímpar de negativos resulta em produto negativo
    assert sum_product([-2, 3, 4]) == [5, -24]


def test_c7_r1():
    # [R1/normal] Todos os elementos iguais a 1: produto 1 e soma igual ao tamanho da lista
    assert sum_product([1, 1, 1]) == [3, 1]


def test_c8_r1():
    # [R1/normal] Lista de apenas zeros: soma e produto são 0
    assert sum_product([0, 0, 0]) == [0, 0]


def test_c9_r1():
    # [R1/normal] Valores grandes: a soma e o produto devem ser exatos (inteiros de precisão arbitrária)
    assert sum_product([10**20, 10**20]) == [2*10**20, 10**40]
