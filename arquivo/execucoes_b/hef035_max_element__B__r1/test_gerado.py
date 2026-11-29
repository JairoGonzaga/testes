"""Testes gerados pela condição B (agente) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista com inteiros positivos retorna o maior elemento (exemplo da docstring)
    assert max_element([1, 2, 3]) == 3


def test_c2_r1():
    # [R1/normal] Lista mista com negativos, repetidos e zero retorna o maior elemento (exemplo da docstring)
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_c3_r1():
    # [R1/normal] Lista com um único elemento retorna esse próprio elemento
    assert max_element([7]) == 7


def test_c4_r1():
    # [R1/normal] Lista somente com negativos retorna o de maior valor (menos negativo)
    assert max_element([-10, -3, -7]) == -3


def test_c5_r1():
    # [R1/fronteira] Maior elemento na primeira posição da lista
    assert max_element([9, 1, 2, 3]) == 9


def test_c6_r1():
    # [R1/fronteira] Maior elemento na última posição da lista
    assert max_element([1, 2, 3, 9]) == 9


def test_c7_r1():
    # [R1/fronteira] Maior valor aparece repetido; retorna o valor máximo
    assert max_element([4, 8, 8, 2]) == 8


def test_c8_r1():
    # [R1/fronteira] Todos os elementos iguais retornam esse valor
    assert max_element([5, 5, 5]) == 5


def test_c9_r1():
    # [R1/fronteira] Números decimais: retorna o maior valor de ponto flutuante
    assert max_element([1.5, 0.2, 3.75, -1.0]) == pytest.approx(3.75)
