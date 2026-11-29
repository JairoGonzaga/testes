"""Testes gerados pela condição B (agente) para hef047_median."""

import math

import pytest

from alvo import median


def test_c1_r1():
    # [R1/normal] Lista ímpar desordenada: retorna o elemento central após ordenação (exemplo da docstring)
    assert median([3, 1, 2, 4, 5]) == 3


def test_c2_r1():
    # [R1/normal] Lista par com valores negativos e grandes: retorna a média dos dois elementos centrais como float (exemplo da docstring)
    assert median([-10, 4, 6, 1000, 10, 20]) == pytest.approx(15.0)


def test_c3_r1():
    # [R1/normal] Lista com um único elemento: a mediana é o próprio elemento
    assert median([7]) == 7


def test_c4_r1():
    # [R1/normal] Lista par com dois elementos: mediana é a média dos dois
    assert median([1, 2]) == pytest.approx(1.5)


def test_c5_r1():
    # [R1/normal] Lista já ordenada de tamanho ímpar
    assert median([1, 2, 3, 4, 5]) == 3


def test_c6_r1():
    # [R1/normal] Lista em ordem decrescente de tamanho ímpar
    assert median([5, 4, 3, 2, 1]) == 3


def test_c7_r1():
    # [R1/normal] Lista com elementos repetidos de tamanho ímpar
    assert median([2, 2, 2, 5, 9]) == 2


def test_c8_r1():
    # [R1/normal] Lista de tamanho par com elementos negativos apenas
    assert median([-4, -2, -8, -6]) == pytest.approx(-5.0)


def test_c9_r1():
    # [R1/fronteira] Lista com todos os elementos iguais: a mediana é esse valor
    assert median([4, 4, 4, 4]) == pytest.approx(4.0)


def test_c10_r1():
    # [R1/fronteira] Lista com valores de ponto flutuante de tamanho ímpar
    assert median([0.5, 2.5, 1.5]) == pytest.approx(1.5)


def test_c11_r1():
    # [R1/fronteira] Lista com valores grandes (inteiros muito grandes) de tamanho par
    assert median([10**30, 10**30 + 2]) == 10**30 + 1
