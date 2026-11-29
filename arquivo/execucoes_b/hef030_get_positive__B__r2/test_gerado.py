"""Testes gerados pela condição B (agente) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Lista mista com negativos e zero: deve devolver apenas os positivos, na mesma ordem (exemplo da docstring)
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Lista com repetições, zero e negativos: mantém duplicatas dos positivos e descarta zero e negativos (exemplo da docstring)
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/fronteira] Lista vazia: não há positivos, deve devolver lista vazia
    assert get_positive([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista contendo apenas zero: zero não é positivo, deve devolver lista vazia
    assert get_positive([0]) == []


def test_c5_r1():
    # [R1/fronteira] Lista somente com negativos: deve devolver lista vazia
    assert get_positive([-1, -2, -3]) == []


def test_c6_r1():
    # [R1/fronteira] Lista somente com positivos: deve devolver a própria lista com todos os elementos
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_c7_r1():
    # [R1/fronteira] Valor positivo mínimo em ponto flutuante (0.001) é incluído e -0.001 é excluído
    assert get_positive([-0.001, 0.001]) == [0.001]
