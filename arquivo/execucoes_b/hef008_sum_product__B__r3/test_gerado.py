"""Testes gerados pela condição B (agente) para hef008_sum_product."""

import math

import pytest

from alvo import sum_product


def test_c1_r1():
    # [R1/normal] Lista vazia: soma deve ser 0 e produto deve ser 1 (elementos neutros)
    assert sum_product([]) == [0, 1]


def test_c2_r1():
    # [R1/normal] Lista com inteiros positivos: retorna soma e produto de todos os elementos
    assert sum_product([1, 2, 3, 4]) == [10, 24]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento: soma e produto são o próprio elemento
    assert sum_product([5]) == [5, 5]


def test_c4_r1():
    # [R1/fronteira] Lista contendo zero: produto deve ser 0, soma não é afetada pelo zero
    assert sum_product([0, 3, 7]) == [10, 0]


def test_c5_r1():
    # [R1/normal] Lista com inteiros negativos: soma e produto com sinais corretos
    assert sum_product([-1, -2, 3]) == [0, 6]


def test_c6_r1():
    # [R1/normal] Lista com um único elemento negativo: soma e produto iguais ao próprio valor negativo
    assert sum_product([-4]) == [-4, -4]


def test_c7_r1():
    # [R1/normal] Lista de apenas zeros: soma e produto devem ser 0
    assert sum_product([0, 0, 0]) == [0, 0]
