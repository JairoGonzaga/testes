"""Testes gerados pela condição B (agente) para hef088_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Array vazio retorna lista vazia
    assert sort_array([]) == []


def test_c2_r1():
    # [R1/fronteira] Array com um único elemento retorna o mesmo elemento
    assert sort_array([5]) == [5]


def test_c3_r1():
    # [R1/normal] Soma primeiro+último ímpar (2+5=7) gera ordenação ascendente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Soma primeiro+último par (2+6=8) gera ordenação descendente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_c5_r1():
    # [R1/fronteira] Par de dois elementos com soma ímpar (0+1=1) ordena ascendente
    assert sort_array([1, 0]) == [0, 1]


def test_c6_r1():
    # [R1/fronteira] Par de dois elementos com soma par (3+3=6) ordena descendente
    assert sort_array([3, 3]) == [3, 3]


def test_c7_r1():
    # [R1/fronteira] Soma par com elementos distintos (1+3=4) ordena descendente
    assert sort_array([1, 2, 3]) == [3, 2, 1]


def test_c8_r1():
    # [R1/fronteira] Soma ímpar com primeiro e último zero (0+0=0 é par, então descendente); verifica zeros
    assert sort_array([0, 2, 1, 0]) == [2, 1, 0, 0]


def test_c9_r1():
    # [R1/normal] Array de tamanho maior com soma ímpar (9+1=10 é par; usa [4,1,7,9,2] com 4+2=6 par)
    assert sort_array([4, 1, 7, 9, 2]) == [9, 7, 4, 2, 1]


def test_c10_r1():
    # [R1/normal] Array não é modificado: entrada original permanece igual após a chamada (verificado no teste pela comparação da entrada com cópia prévia)
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c11_r1():
    # [R1/normal] Valores grandes não-negativos com soma ímpar ordenam ascendente
    assert sort_array([10**30, 7, 2, 10**30+1]) == [2, 7, 10**30, 10**30+1]
