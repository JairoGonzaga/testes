"""Testes gerados pela condição B (agente) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Lista mista de positivos e negativos; devolve somente os positivos na ordem original
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Lista com positivos, negativos e zero; zero não é positivo e deve ser excluído, preservando a ordem
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/fronteira] Lista vazia deve devolver lista vazia
    assert get_positive([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista contendo somente zero; zero não é positivo, resultado vazio
    assert get_positive([0]) == []


def test_c5_r1():
    # [R1/fronteira] Lista somente com negativos; resultado vazio
    assert get_positive([-1, -2, -3]) == []


def test_c6_r1():
    # [R1/fronteira] Lista somente com positivos; todos devem ser devolvidos sem alteração
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_c7_r1():
    # [R1/fronteira] Menor número positivo (0.001 e 1) são considerados positivos; valores muito próximos de zero, positivos ou negativos, são classificados corretamente
    assert get_positive([-0.001, 0.001, 0, 1]) == [0.001, 1]


def test_c8_r1():
    # [R1/normal] Duplicatas de positivos devem ser mantidas, pois a regra apenas filtra por sinal
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_c9_r1():
    # [R1/fronteira] Inteiros grandes positivos são devolvidos corretamente
    assert get_positive([10**30, -10**30]) == [10**30]


def test_c10_r1():
    # [R1/normal] Números de ponto flutuante positivos são devolvidos e negativos são removidos
    assert get_positive([-1.5, 2.5, 0.0, 3.75]) == [2.5, 3.75]
