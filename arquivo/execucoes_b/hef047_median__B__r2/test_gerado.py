"""Testes gerados pela condição B (agente) para hef047_median."""

import math

import pytest

from alvo import median


def test_c1_r1():
    # [R1/normal] Lista com número ímpar de elementos desordenada retorna o elemento central após ordenação (exemplo da docstring)
    assert median([3, 1, 2, 4, 5]) == 3


def test_c2_r1():
    # [R1/normal] Lista com número par de elementos retorna a média dos dois elementos centrais, como float (exemplo da docstring)
    assert median([-10, 4, 6, 1000, 10, 20]) == pytest.approx(15.0)


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento retorna esse próprio elemento
    assert median([7]) == 7


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos retorna a média aritmética deles
    assert median([1, 2]) == pytest.approx(1.5)


def test_c5_r1():
    # [R1/normal] Lista já ordenada com número ímpar de elementos retorna o central
    assert median([1, 2, 3, 4, 5]) == 3


def test_c6_r1():
    # [R1/normal] Lista ordenada decrescente com número ímpar de elementos retorna o central
    assert median([5, 4, 3, 2, 1]) == 3


def test_c7_r1():
    # [R1/normal] Lista com elementos repetidos retorna a mediana correta
    assert median([2, 2, 2, 5, 9]) == 2


def test_c8_r1():
    # [R1/normal] Lista somente com valores negativos retorna a mediana correta
    assert median([-5, -1, -3]) == -3


def test_c9_r1():
    # [R1/normal] Lista com números de ponto flutuante de tamanho par retorna média dos centrais
    assert median([1.5, 2.5, 3.5, 4.5]) == pytest.approx(3.0)
