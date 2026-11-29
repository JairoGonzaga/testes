"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com lista de três inteiros positivos
    r = incr_list([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com lista maior e valores repetidos
    r = incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123])
    assert type(r).__name__ == 'list'
    assert r == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_c3_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    r = incr_list([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento
    r = incr_list([7])
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c5_r1():
    # [R1/fronteira] Lista com zero, que deve virar 1
    r = incr_list([0])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c6_r1():
    # [R1/fronteira] Lista com -1, que deve virar 0
    r = incr_list([-1])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c7_r1():
    # [R1/normal] Lista apenas com negativos
    r = incr_list([-5, -3, -10])
    assert type(r).__name__ == 'list'
    assert r == [-4, -2, -9]


def test_c8_r1():
    # [R1/normal] Lista misturando negativos, zero e positivos
    r = incr_list([-2, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [-1, 1, 3]


def test_c9_r1():
    # [R1/normal] Lista com todos os elementos iguais
    r = incr_list([4, 4, 4, 4])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5, 5]


def test_c10_r1():
    # [R1/normal] Lista já em ordem crescente
    r = incr_list([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 4, 5, 6]


def test_c11_r1():
    # [R1/normal] Lista em ordem decrescente
    r = incr_list([9, 7, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [10, 8, 6, 4]


def test_c12_r1():
    # [R1/normal] Lista com um valor grande para verificar aritmética
    r = incr_list([999, 1000])
    assert type(r).__name__ == 'list'
    assert r == [1000, 1001]


def test_c13_r1():
    # [R1/normal] Lista com dois elementos
    r = incr_list([10, 20])
    assert type(r).__name__ == 'list'
    assert r == [11, 21]


def test_c14_r1():
    # [R1/normal] Lista com números de um dígito em sequência
    r = incr_list([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def test_c15_r1():
    # [R1/normal] Lista com valores negativos de magnitude 1 e 2
    r = incr_list([-1, -2])
    assert type(r).__name__ == 'list'
    assert r == [0, -1]


def test_c16_r1():
    # [R1/fronteira] Lista de zeros, cada elemento deve virar 1
    r = incr_list([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 1]


def test_c17_r1():
    # [R1/normal] Lista com repetições alternadas de dois valores
    r = incr_list([3, 8, 3, 8])
    assert type(r).__name__ == 'list'
    assert r == [4, 9, 4, 9]


def test_c18_r1():
    # [R1/normal] Lista com valores pequenos e grandes misturados
    r = incr_list([1, 100, 2, 200])
    assert type(r).__name__ == 'list'
    assert r == [2, 101, 3, 201]


def test_c19_r1():
    # [R1/normal] Lista com dez elementos distintos
    r = incr_list([11, 12, 13, 14, 15, 16, 17, 18, 19, 20])
    assert type(r).__name__ == 'list'
    assert r == [12, 13, 14, 15, 16, 17, 18, 19, 20, 21]


def test_c20_r1():
    # [R1/normal] Lista contendo o mesmo valor negativo repetido
    r = incr_list([-7, -7])
    assert type(r).__name__ == 'list'
    assert r == [-6, -6]


def test_c21_r1():
    # [R1/normal] Lista com valores em ordem não monotônica
    r = incr_list([5, 1, 4, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [6, 2, 5, 3, 4]


def test_c22_r1():
    # [R1/fronteira] Lista contendo inteiro com sinal oposto ao limite de zero (-2 e 2)
    r = incr_list([-2, 2])
    assert type(r).__name__ == 'list'
    assert r == [-1, 3]
