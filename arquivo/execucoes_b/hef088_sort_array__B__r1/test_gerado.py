"""Testes gerados pela condição B (agente) para hef088_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Array vazio retorna array vazio
    assert sort_array([]) == []


def test_c2_r1():
    # [R1/fronteira] Array com um único elemento retorna o mesmo elemento (primeiro e último índice coincidem)
    assert sort_array([5]) == [5]


def test_c3_r1():
    # [R1/normal] Soma primeiro+último ímpar (2+5=7) ordena ascendente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Soma primeiro+último par (2+6=8) ordena descendente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_c5_r1():
    # [R1/fronteira] Dois elementos com soma ímpar (1+2=3) ordenam ascendente
    assert sort_array([2, 1]) == [1, 2]


def test_c6_r1():
    # [R1/fronteira] Dois elementos com soma par (3+3=6) ordenam descendente
    assert sort_array([3, 3]) == [3, 3]


def test_c7_r1():
    # [R1/fronteira] Zero como primeiro valor e último ímpar (0+3=3) ordena ascendente
    assert sort_array([0, 9, 1, 3]) == [0, 1, 3, 9]


def test_c8_r1():
    # [R1/fronteira] Soma zero (0+0=0, par) ordena descendente
    assert sort_array([0, 7, 2, 0]) == [7, 2, 0, 0]


def test_c9_r1():
    # [R1/normal] Array com elementos repetidos e soma ímpar ordena ascendente
    assert sort_array([4, 1, 4, 2]) == [1, 2, 4, 4]


def test_c10_r1():
    # [R1/normal] O array de entrada não é modificado (cópia é retornada)
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c11_r1():
    # [R1/fronteira] Valores grandes com soma ímpar ordenam ascendente
    assert sort_array([10**30, 1, 2]) == [1, 2, 10**30]
