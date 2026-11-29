"""Testes gerados pela condição B (agente) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos crescente: retorna o maior elemento (exemplo da docstring)
    assert max_element([1, 2, 3]) == 3


def test_c2_r1():
    # [R1/normal] Lista mista com negativos, repetidos e zero: retorna o maior valor (exemplo da docstring)
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_c3_r1():
    # [R1/normal] Maior elemento no início da lista
    assert max_element([10, 2, 7, 4]) == 10


def test_c4_r1():
    # [R1/normal] Maior elemento no final da lista
    assert max_element([2, 4, 7, 10]) == 10


def test_c5_r1():
    # [R1/normal] Lista somente com números negativos: retorna o de maior valor (o menos negativo)
    assert max_element([-5, -1, -10, -3]) == -1


def test_c6_r1():
    # [R1/normal] Lista com todos os elementos iguais
    assert max_element([7, 7, 7]) == 7


def test_c7_r1():
    # [R1/normal] Maior elemento aparece mais de uma vez
    assert max_element([4, 9, 2, 9, 1]) == 9


def test_c8_r1():
    # [R1/fronteira] Lista com um único elemento: esse elemento é o máximo
    assert max_element([42]) == 42


def test_c9_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    assert max_element([-8]) == -8


def test_c10_r1():
    # [R1/fronteira] Lista com um único elemento zero
    assert max_element([0]) == 0


def test_c11_r1():
    # [R1/fronteira] Lista com valores de ponto flutuante: retorna o maior float
    assert max_element([1.5, 0.2, 3.75, -2.0]) == pytest.approx(3.75)


def test_c12_r1():
    # [R1/fronteira] Lista com inteiros muito grandes (além de 64 bits)
    assert max_element([10**30, 10**20, 5]) == 10**30
