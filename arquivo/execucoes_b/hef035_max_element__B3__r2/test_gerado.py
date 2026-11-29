"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista ordenada crescente; máximo é o último elemento
    r = max_element([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Lista desordenada com negativos e repetições (exemplo da docstring)
    r = max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    assert type(r).__name__ == 'int'
    assert r == 123


def test_c3_r1():
    # [R1/normal] Lista ordenada decrescente; máximo é o primeiro elemento
    r = max_element([9, 7, 4, 1])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c4_r1():
    # [R1/normal] Máximo no meio da lista
    r = max_element([2, 8, 5])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c5_r1():
    # [R1/normal] Todos os elementos negativos
    r = max_element([-7, -2, -9, -4])
    assert type(r).__name__ == 'int'
    assert r == -2


def test_c6_r1():
    # [R1/normal] Mistura de negativos e positivos, máximo positivo
    r = max_element([-1, 4, -6, 3])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] Elementos repetidos no topo
    r = max_element([3, 8, 8, 2])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c8_r1():
    # [R1/normal] Máximo é zero, com negativos ao redor
    r = max_element([-3, 0, -1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Lista com valores float
    r = max_element([1.5, 2.25, 0.75])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.25, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Lista com grande magnitude de inteiros
    r = max_element([10, 1000, 99, 500])
    assert type(r).__name__ == 'int'
    assert r == 1000


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento; o máximo é o próprio elemento
    r = max_element([42])
    assert type(r).__name__ == 'int'
    assert r == 42


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos, segundo maior
    r = max_element([4, 6])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c13_r1():
    # [R1/fronteira] Lista com dois elementos, primeiro maior
    r = max_element([6, 4])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c14_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    r = max_element([-5])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c15_r1():
    # [R1/fronteira] Lista com um único elemento zero
    r = max_element([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Todos os elementos iguais
    r = max_element([7, 7, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c17_r1():
    # [R1/fronteira] Diferença mínima entre dois elementos próximos em float
    r = max_element([1.0, 1.0001])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0001, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/fronteira] Máximo na última posição com lista mais longa
    r = max_element([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c19_r1():
    # [R1/fronteira] Máximo na primeira posição com lista mais longa
    r = max_element([10, 9, 8, 7, 6, 5, 4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c23_r1():
    # [R1/normal] Passagem do argumento por keyword 'l'
    r = max_element(l=[3, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c24_r1():
    # [R1/fronteira] Lista com infinito positivo como máximo
    r = max_element([1, float('inf'), 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(float('inf'), rel=1e-06, abs=1e-06)
