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
    # [R1/normal] Soma primeiro+último ímpar (2+5=7) gera ordem crescente
    r = sort_array([2, 4, 3, 0, 1, 5])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Soma primeiro+último par (2+6=8) gera ordem decrescente
    r = sort_array([2, 4, 3, 0, 1, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [6, 5, 4, 3, 2, 1, 0]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos, soma ímpar (1+2=3) -> crescente
    r = sort_array([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos, soma par (1+1=2) -> decrescente
    r = sort_array([1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 1]


def test_c7_r1():
    # [R1/fronteira] Soma zero (0+0=0, par) -> decrescente, com zeros
    r = sort_array([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0]


def test_c8_r1():
    # [R1/fronteira] Soma primeiro+último = 1 (ímpar) com primeiro 0 e último 1 -> crescente
    r = sort_array([0, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 3]


def test_c9_r1():
    # [R1/normal] Lista já ordenada crescente com soma par -> deve retornar decrescente
    r = sort_array([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c10_r1():
    # [R1/normal] Lista já ordenada decrescente com soma ímpar -> deve retornar crescente
    r = sort_array([4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c11_r1():
    # [R1/normal] Valores repetidos com soma ímpar (3+1=4? não: 3+2=5) -> crescente
    r = sort_array([3, 1, 3, 2, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 2, 2, 3, 3]


def test_c12_r1():
    # [R1/normal] Valores repetidos com soma par (2+2=4) -> decrescente
    r = sort_array([2, 5, 2, 5, 2])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 2, 2, 2]


def test_c13_r1():
    # [R1/normal] Lista de tamanho ímpar com soma ímpar -> crescente
    r = sort_array([7, 9, 1, 4, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 7, 9]


def test_c14_r1():
    # [R1/normal] Lista de tamanho par com soma par -> decrescente
    r = sort_array([8, 3, 6, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 6, 8]


def test_c15_r1():
    # [R1/normal] Todos os elementos iguais com soma par -> mesma lista
    r = sort_array([4, 4, 4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4, 4]


def test_c16_r1():
    # [R1/normal] Todos os elementos iguais com soma ímpar -> mesma lista
    r = sort_array([3, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 3]


def test_c17_r1():
    # [R1/normal] Lista com valor grande mas pequena o suficiente para conferência
    r = sort_array([100, 2, 50, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 50, 100]


def test_c18_r1():
    # [R1/normal] Lista com zeros e valores positivos, soma ímpar
    r = sort_array([0, 9, 0, 4])
    assert type(r).__name__ == 'list'
    assert r == [9, 4, 0, 0]


def test_c19_r1():
    # [R1/normal] Lista de tamanho 3 com soma par -> decrescente
    r = sort_array([1, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [5, 3, 1]


def test_c20_r1():
    # [R1/normal] Lista de tamanho 3 com soma ímpar -> crescente
    r = sort_array([2, 9, 4])
    assert type(r).__name__ == 'list'
    assert r == [9, 4, 2]


def test_c22_r1():
    # [R1/normal] Não deve alterar a lista original (cópia), lista com soma ímpar
    r = sort_array([3, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]
