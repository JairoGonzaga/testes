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
    # [R1/normal] Soma primeiro+último ímpar (2+5=7) ordena em ordem crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Soma primeiro+último par (2+6=8) ordena em ordem decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_c5_r1():
    # [R1/fronteira] Soma primeiro+último igual a zero (par) ordena em ordem decrescente
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


def test_c6_r1():
    # [R1/fronteira] Dois elementos com soma ímpar (1+2=3) ordenam em ordem crescente
    assert sort_array([2, 1]) == [1, 2]


def test_c7_r1():
    # [R1/fronteira] Dois elementos com soma par (1+3=4) ordenam em ordem decrescente
    assert sort_array([1, 3]) == [3, 1]


def test_c8_r1():
    # [R1/normal] Dois elementos distintos com soma par ordenam em ordem decrescente
    assert sort_array([1, 5]) == [5, 1]


def test_c9_r1():
    # [R1/normal] Array com elementos repetidos, soma par, ordena decrescente preservando repetições
    assert sort_array([4, 2, 4, 2]) == [4, 4, 2, 2]


def test_c10_r1():
    # [R1/normal] Não altera o array de entrada (cópia é retornada)
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c11_r1():
    # [R1/fronteira] Valores grandes com soma ímpar ordenam em ordem crescente
    assert sort_array([10**30, 7, 2]) == [2, 7, 10**30]
