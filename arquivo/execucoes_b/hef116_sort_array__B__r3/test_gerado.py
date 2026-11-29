"""Testes gerados pela condição B (agente) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena por quantidade de bits 1 e, em empate, pelo valor decimal (ex.: 1 e 2 e 4 têm um bit 1, 3 tem dois, 5 tem dois)
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 4, 3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero: 0 possui zero bits 1 e deve vir primeiro
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 4, 3]


def test_c3_r1():
    # [R1/normal] Desempate pelo valor decimal entre números com mesma contagem de bits 1 (1,2,4,8 têm um bit 1)
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_c4_r1():
    # [R1/normal] Ordenação por contagem de bits 1 mesmo quando o valor decimal maior tem menos bits 1 (7 tem três bits 1, 8 tem um)
    assert sort_array([7, 8]) == [8, 7]


def test_c5_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert sort_array([]) == []


def test_c6_r1():
    # [R1/fronteira] Lista com um único elemento retorna o mesmo elemento
    assert sort_array([5]) == [5]


def test_c7_r1():
    # [R1/fronteira] Lista apenas com zeros permanece inalterada (todos têm zero bits 1 e mesmo valor)
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_c8_r1():
    # [R1/normal] Elementos repetidos são mantidos e ordenados pela mesma regra
    assert sort_array([3, 1, 3, 2]) == [1, 2, 3, 3]


def test_c9_r1():
    # [R1/fronteira] Inteiro grande com muitos bits 1 (2**20 - 1 possui 20 bits 1) deve ficar após valores com menos bits 1
    assert sort_array([2**20 - 1, 1024]) == [1024, 2**20 - 1]


def test_c10_r1():
    # [R1/normal] Ordenação com grande número de elementos de mesma contagem preserva ordem crescente decimal
    assert sort_array([15, 23, 27, 29, 30]) == [23, 27, 29, 30, 15]
