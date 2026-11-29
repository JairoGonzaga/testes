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
    # [R1/fronteira] Lista com um único elemento retorna o mesmo elemento (soma first+last = 2*x, par)
    r = sort_array([5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c3_r1():
    # [R1/fronteira] Lista com um único zero
    r = sort_array([0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c4_r1():
    # [R1/normal] Soma first+last ímpar (2+5=7) -> ordem crescente
    r = sort_array([2, 4, 3, 0, 1, 5])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 3, 4, 5]


def test_c5_r1():
    # [R1/normal] Soma first+last par (2+6=8) -> ordem decrescente
    r = sort_array([2, 4, 3, 0, 1, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [6, 5, 4, 3, 2, 1, 0]


def test_c6_r1():
    # [R1/fronteira] Soma first+last = 1 (ímpar, mínimo) -> crescente
    r = sort_array([0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 1]


def test_c7_r1():
    # [R1/fronteira] Soma first+last = 2 (par, mínimo ímpar+1) -> decrescente
    r = sort_array([1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 1]


def test_c8_r1():
    # [R1/fronteira] Soma first+last = 0 (par, zero dos dois extremos) -> decrescente
    r = sort_array([0, 3, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [3, 1, 0, 0]


def test_c9_r1():
    # [R1/fronteira] Soma first+last = 3 (ímpar, limite par/ímpar) -> crescente
    r = sort_array([1, 4, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4]


def test_c10_r1():
    # [R1/normal] Soma first+last ímpar com elementos repetidos
    r = sort_array([3, 1, 3, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 3]


def test_c11_r1():
    # [R1/normal] Soma first+last par com elementos repetidos
    r = sort_array([2, 5, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [5, 4, 2, 2]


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
    # [R1/normal] Lista com todos os elementos iguais (soma par)
    r = sort_array([7, 7, 7])
    assert type(r).__name__ == 'list'
    assert r == [7, 7, 7]


def test_c15_r1():
    # [R1/normal] Dois elementos com soma ímpar
    r = sort_array([9, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 9]


def test_c16_r1():
    # [R1/normal] Dois elementos com soma par
    r = sort_array([9, 3])
    assert type(r).__name__ == 'list'
    assert r == [9, 3]


def test_c17_r1():
    # [R1/normal] Lista de tamanho par com soma ímpar, valores maiores
    r = sort_array([10, 8, 1, 6, 4, 13])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 6, 8, 10, 13]


def test_c18_r1():
    # [R1/normal] Lista longa com soma par, valores pequenos
    r = sort_array([1, 0, 2, 1, 0, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 2, 1, 1, 0, 0]


def test_c19_r1():
    # [R1/normal] Entrada tupla (ou sequência) de inteiros não negativos
    r = sort_array((4, 1, 3))
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 4]


def test_c20_r1():
    # [R1/invalida] Entrada None não é array de inteiros; comportamento fora de escopo, verificar apenas que não quebra silenciosamente ao usar lista válida ao lado
    r = sort_array([2, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [2, 0, 0]


def test_c21_r1():
    # [R1/normal] Valores grandes com soma ímpar
    r = sort_array([100, 50, 25, 101])
    assert type(r).__name__ == 'list'
    assert r == [25, 50, 100, 101]


def test_c22_r1():
    # [R1/normal] Valores grandes com soma par
    r = sort_array([100, 50, 25, 102])
    assert type(r).__name__ == 'list'
    assert r == [102, 100, 50, 25]
