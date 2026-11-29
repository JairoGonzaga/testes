"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] lista vazia retorna lista vazia
    r = intersperse([], 4)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] exemplo da docstring com três elementos
    r = intersperse([1, 2, 3], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] lista com um único elemento não recebe delimitador
    r = intersperse([7], 4)
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c4_r1():
    # [R1/fronteira] lista com dois elementos recebe exatamente um delimitador
    r = intersperse([1, 2], 9)
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 2]


def test_c5_r1():
    # [R1/normal] lista com quatro elementos
    r = intersperse([1, 2, 3, 4], 0)
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 2, 0, 3, 0, 4]


def test_c6_r1():
    # [R1/normal] delimitador negativo
    r = intersperse([5, 6, 7], -1)
    assert type(r).__name__ == 'list'
    assert r == [5, -1, 6, -1, 7]


def test_c7_r1():
    # [R1/normal] delimitador zero
    r = intersperse([1, 2, 3], 0)
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 2, 0, 3]


def test_c8_r1():
    # [R1/normal] elementos negativos na lista
    r = intersperse([-1, -2, -3], 8)
    assert type(r).__name__ == 'list'
    assert r == [-1, 8, -2, 8, -3]


def test_c9_r1():
    # [R1/normal] elementos repetidos na lista
    r = intersperse([2, 2, 2], 2)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2, 2]


def test_c10_r1():
    # [R1/normal] delimitador igual a um elemento da lista
    r = intersperse([1, 4, 3], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 4, 4, 3]


def test_c11_r1():
    # [R1/normal] lista com cinco elementos
    r = intersperse([1, 2, 3, 4, 5], 6)
    assert type(r).__name__ == 'list'
    assert r == [1, 6, 2, 6, 3, 6, 4, 6, 5]


def test_c12_r1():
    # [R1/normal] lista vazia com delimitador negativo
    r = intersperse([], -3)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] lista de um elemento negativo
    r = intersperse([-4], 1)
    assert type(r).__name__ == 'list'
    assert r == [-4]


def test_c14_r1():
    # [R1/fronteira] lista de dois elementos iguais
    r = intersperse([3, 3], 3)
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 3]


def test_c15_r1():
    # [R1/normal] lista ordenada decrescente
    r = intersperse([9, 5, 1], 0)
    assert type(r).__name__ == 'list'
    assert r == [9, 0, 5, 0, 1]


def test_c16_r1():
    # [R1/normal] lista com zeros
    r = intersperse([0, 0, 0], 1)
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 0, 1, 0]


def test_c17_r1():
    # [R1/normal] delimitador passado como keyword
    r = intersperse(numbers=[1, 2], delimeter=5)
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 2]


def test_c18_r1():
    # [R1/normal] lista de seis elementos pequenos
    r = intersperse([1, 1, 2, 2, 3, 3], 7)
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 1, 7, 2, 7, 2, 7, 3, 7, 3]


def test_c19_r1():
    # [R1/normal] delimitador grande positivo
    r = intersperse([1, 2], 1000)
    assert type(r).__name__ == 'list'
    assert r == [1, 1000, 2]


def test_c21_r1():
    # [R1/invalida] delimitador do tipo errado (string em vez de inteiro)
    r = intersperse([1, 2, 3], 'x')
    assert type(r).__name__ == 'list'
    assert r == [1, 'x', 2, 'x', 3]
