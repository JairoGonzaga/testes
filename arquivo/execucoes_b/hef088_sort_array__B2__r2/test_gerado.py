"""Testes gerados pela condição B2 (agente v2) para hef088_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] array vazio retorna lista vazia
    assert sort_array([]) == []


def test_c2_r1():
    # [R1/normal] array com um único elemento retorna o próprio elemento (soma first+last = 2*5 = 10, par, ordem decrescente trivial)
    assert sort_array([5]) == [5]


def test_c3_r1():
    # [R1/normal] soma first+last = 2+5 = 7 (ímpar) -> ordem crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] soma first+last = 2+6 = 8 (par) -> ordem decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_c5_r1():
    # [R1/normal] dois elementos com soma ímpar (1+2=3) -> crescente
    assert sort_array([2, 1]) == [1, 2]


def test_c6_r1():
    # [R1/normal] dois elementos com soma par (3+3=6) -> decrescente, com valores iguais
    assert sort_array([3, 3]) == [3, 3]


def test_c7_r1():
    # [R1/normal] dois elementos com soma par distintos (1+3=4) -> decrescente
    assert sort_array([1, 3]) == [3, 1]


def test_c8_r1():
    # [R1/normal] soma first+last = 0+1 = 1 (ímpar) -> crescente
    assert sort_array([1, 0]) == [0, 1]


def test_c9_r1():
    # [R1/normal] soma first+last = 0+0 = 0 (par) -> decrescente, com zeros
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


def test_c10_r1():
    # [R1/normal] soma first+last = 4+5 = 9 (ímpar) -> crescente com repetições
    assert sort_array([4, 2, 4, 1, 5]) == [1, 2, 4, 4, 5]


def test_c11_r1():
    # [R1/normal] soma first+last = 1+1 = 2 (par) -> decrescente, todos iguais
    assert sort_array([1, 1, 1]) == [1, 1, 1]


def test_c12_r1():
    # [R1/normal] soma first+last = 10+1 = 11 (ímpar) -> crescente com valores grandes
    assert sort_array([10, 50, 7, 100, 1]) == [1, 7, 10, 50, 100]


def test_c13_r1():
    # [R1/normal] soma first+last = 9+9 = 18 (par) -> decrescente com elementos repetidos
    assert sort_array([9, 2, 8, 2, 9]) == [9, 8, 2, 2, 9]


def test_c14_r1():
    # [R1/normal] soma first+last = 3+6 = 9 (ímpar) -> crescente com 7 elementos
    assert sort_array([3, 9, 0, 7, 2, 5, 6]) == [0, 2, 3, 5, 6, 7, 9]


def test_c15_r1():
    # [R1/fronteira] soma first+last = 0 (limite inferior, par) -> decrescente, zero como primeiro e último
    assert sort_array([0, 5, 2, 0]) == [5, 2, 0, 0]


def test_c16_r1():
    # [R1/fronteira] soma first+last = 1 (limite, ímpar) -> crescente, primeiro 0 e último 1
    assert sort_array([0, 9, 4, 1]) == [0, 1, 4, 9]


def test_c17_r1():
    # [R1/fronteira] soma first+last = 2 (par, logo acima do ímpar) -> decrescente com primeiro 1 e último 1
    assert sort_array([1, 0, 2, 1]) == [2, 1, 1, 0]


def test_c18_r1():
    # [R1/fronteira] array de dois elementos iguais a zero (soma 0, par) -> decrescente
    assert sort_array([0, 0]) == [0, 0]


def test_c19_r1():
    # [R1/normal] valores muito grandes com soma ímpar -> crescente
    assert sort_array([10**6, 3, 10**6 + 1]) == [3, 10**6, 10**6 + 1]


def test_c20_r1():
    # [R1/normal] array de tamanho 1 com valor zero -> retorna [0]
    assert sort_array([0]) == [0]


def test_c21_r1():
    # [R1/normal] soma first+last = 7+8 = 15 (ímpar) -> crescente com 4 elementos
    assert sort_array([7, 3, 1, 8]) == [1, 3, 7, 8]


def test_c22_r1():
    # [R1/normal] soma first+last = 6+2 = 8 (par) -> decrescente com 4 elementos
    assert sort_array([6, 3, 1, 2]) == [6, 3, 2, 1]


def test_c23_r1():
    # [R1/normal] retorno é uma lista (não tupla) para entrada lista
    assert sort_array([2, 1]) == [1, 2]
