"""Testes gerados pela condição B (agente) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Lista mista com negativos e zero; deve retornar apenas positivos na ordem original (exemplo da docstring)
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Lista com múltiplos positivos repetidos, zero e negativos; preserva repetições e ordem (exemplo da docstring)
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/fronteira] Zero não é positivo e deve ser excluído
    assert get_positive([0]) == []


def test_c4_r1():
    # [R1/fronteira] Menor inteiro positivo (1) é incluído
    assert get_positive([1]) == [1]


def test_c5_r1():
    # [R1/fronteira] Menor negativo (-1) é excluído
    assert get_positive([-1]) == []


def test_c6_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert get_positive([]) == []


def test_c7_r1():
    # [R1/fronteira] Lista somente com negativos e zero retorna lista vazia
    assert get_positive([-5, 0, -10, 0]) == []


def test_c8_r1():
    # [R1/fronteira] Lista somente com positivos retorna todos os elementos na mesma ordem
    assert get_positive([4, 1, 7, 1]) == [4, 1, 7, 1]


def test_c9_r1():
    # [R1/normal] Números de ponto flutuante positivos são considerados positivos
    assert get_positive([0.5, -0.5, 2.25, 0.0]) == [0.5, 2.25]


def test_c10_r1():
    # [R1/fronteira] Inteiro muito grande positivo é incluído e negativo correspondente é excluído
    assert get_positive([10**30, -10**30]) == [10**30]
