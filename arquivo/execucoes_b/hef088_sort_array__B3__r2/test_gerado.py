"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef088_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    r = sort_array([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/fronteira] Lista com um único elemento retorna o mesmo elemento
    r = sort_array([5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento zero
    r = sort_array([0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c4_r1():
    # [R1/normal] Soma primeiro+último ímpar (2+5=7) implica ordem crescente
    r = sort_array([2, 4, 3, 0, 1, 5])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 3, 4, 5]


def test_c5_r1():
    # [R1/normal] Soma primeiro+último par (2+6=8) implica ordem decrescente
    r = sort_array([2, 4, 3, 0, 1, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [6, 5, 4, 3, 2, 1, 0]


def test_c6_r1():
    # [R1/fronteira] Duas posições com soma ímpar (0+1=1) em ordem crescente
    r = sort_array([1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1]


def test_c7_r1():
    # [R1/fronteira] Duas posições com soma par (1+1=2) em ordem decrescente
    r = sort_array([1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 1]


def test_c8_r1():
    # [R1/fronteira] Soma zero (0+0=0, par) implica ordem decrescente
    r = sort_array([0, 3, 0])
    assert type(r).__name__ == 'list'
    assert r == [3, 0, 0]


def test_c9_r1():
    # [R1/fronteira] Lista de dois elementos iguais com soma par
    r = sort_array([3, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 3]


def test_c10_r1():
    # [R1/normal] Soma ímpar com elementos repetidos
    r = sort_array([4, 1, 4, 2, 2])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 2, 2, 1]


def test_c11_r1():
    # [R1/normal] Soma par com elementos repetidos
    r = sort_array([3, 1, 3, 5, 1, 3])
    assert type(r).__name__ == 'list'
    assert r == [5, 3, 3, 3, 1, 1]


def test_c12_r1():
    # [R1/normal] Lista já ordenada crescente com soma ímpar
    r = sort_array([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c13_r1():
    # [R1/normal] Lista já ordenada decrescente com soma par
    r = sort_array([4, 3, 2, 2])
    assert type(r).__name__ == 'list'
    assert r == [4, 3, 2, 2]


def test_c14_r1():
    # [R1/normal] Lista com todos os elementos iguais e soma ímpar
    r = sort_array([2, 2, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 3]


def test_c15_r1():
    # [R1/normal] Lista com valores grandes e soma ímpar
    r = sort_array([100, 5, 50, 20])
    assert type(r).__name__ == 'list'
    assert r == [100, 50, 20, 5]


def test_c16_r1():
    # [R1/normal] Lista com valores grandes e soma par
    r = sort_array([100, 5, 50, 30])
    assert type(r).__name__ == 'list'
    assert r == [100, 50, 30, 5]


def test_c17_r1():
    # [R1/normal] Soma ímpar com comprimento ímpar (3 elementos)
    r = sort_array([9, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 9]


def test_c18_r1():
    # [R1/normal] Soma par com comprimento ímpar (3 elementos)
    r = sort_array([9, 7, 1])
    assert type(r).__name__ == 'list'
    assert r == [9, 7, 1]


def test_c19_r1():
    # [R1/normal] Lista com apenas dois elementos distintos e soma ímpar
    r = sort_array([7, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 7]


def test_c20_r1():
    # [R1/normal] Lista com apenas dois elementos distintos e soma par
    r = sort_array([7, 3])
    assert type(r).__name__ == 'list'
    assert r == [7, 3]


def test_c21_r1():
    # [R1/fronteira] Primeiro elemento zero e último ímpar (soma ímpar)
    r = sort_array([0, 9, 4, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 4, 9]


def test_c22_r1():
    # [R1/fronteira] Primeiro e último zero em lista maior (soma par)
    r = sort_array([0, 5, 2, 8, 0])
    assert type(r).__name__ == 'list'
    assert r == [8, 5, 2, 0, 0]


def test_c23_r1():
    # [R1/normal] Lista de seis elementos com soma par e valores variados
    r = sort_array([6, 2, 9, 1, 4, 8])
    assert type(r).__name__ == 'list'
    assert r == [9, 8, 6, 4, 2, 1]


def test_c24_r1():
    # [R1/normal] Lista de sete elementos com soma ímpar e valores variados
    r = sort_array([3, 8, 1, 6, 2, 5, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4, 5, 6, 8]
