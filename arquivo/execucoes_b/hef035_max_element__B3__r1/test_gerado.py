"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista simples com maximo no final
    r = max_element([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Lista do exemplo da docstring com maximo no meio e negativos
    r = max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    assert type(r).__name__ == 'int'
    assert r == 123


def test_c3_r1():
    # [R1/normal] Maximo no inicio da lista
    r = max_element([10, 2, 7, 4])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c4_r1():
    # [R1/normal] Lista somente com numeros negativos
    r = max_element([-5, -2, -9, -3])
    assert type(r).__name__ == 'int'
    assert r == -2


def test_c5_r1():
    # [R1/normal] Lista com elementos repetidos do maximo
    r = max_element([4, 8, 8, 1])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c6_r1():
    # [R1/normal] Lista com mistura de positivos e negativos, maximo positivo
    r = max_element([-1, 0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Lista com floats
    r = max_element([1.5, 2.25, 0.75])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.25, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Lista com zero como maximo (todos nao positivos)
    r = max_element([-3, 0, -1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Lista de strings curtas, maximo lexicografico
    r = max_element(['a', 'c', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'c'


def test_c10_r1():
    # [R1/normal] Lista com um unico elemento negativo
    r = max_element([-7])
    assert type(r).__name__ == 'int'
    assert r == -7


def test_c11_r1():
    # [R1/normal] Lista com um unico elemento positivo
    r = max_element([42])
    assert type(r).__name__ == 'int'
    assert r == 42


def test_c12_r1():
    # [R1/normal] Lista com todos os elementos iguais
    r = max_element([6, 6, 6])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c13_r1():
    # [R1/normal] Lista desordenada com maximo no penultimo lugar
    r = max_element([9, 1, 8, 2])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c14_r1():
    # [R1/normal] Lista ordenada crescente
    r = max_element([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c15_r1():
    # [R1/normal] Lista ordenada decrescente
    r = max_element([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c16_r1():
    # [R1/fronteira] Lista com dois elementos, segundo maior
    r = max_element([3, 9])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c17_r1():
    # [R1/fronteira] Lista com dois elementos, primeiro maior
    r = max_element([9, 3])
    assert type(r).__name__ == 'int'
    assert r == 9
