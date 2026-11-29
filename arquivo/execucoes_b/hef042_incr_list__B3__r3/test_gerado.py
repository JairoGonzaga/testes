"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Lista pequena do exemplo da docstring
    r = incr_list([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Lista de tamanho maior com valores variados (exemplo da docstring)
    r = incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123])
    assert type(r).__name__ == 'list'
    assert r == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_c3_r1():
    # [R1/normal] Lista com um único elemento
    r = incr_list([7])
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c4_r1():
    # [R1/normal] Lista com dois elementos
    r = incr_list([10, 20])
    assert type(r).__name__ == 'list'
    assert r == [11, 21]


def test_c5_r1():
    # [R1/normal] Todos os elementos iguais
    r = incr_list([4, 4, 4, 4])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5, 5]


def test_c6_r1():
    # [R1/normal] Elementos em ordem decrescente
    r = incr_list([9, 7, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [10, 8, 6, 4]


def test_c7_r1():
    # [R1/normal] Elementos já em ordem crescente
    r = incr_list([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 4, 5, 6]


def test_c8_r1():
    # [R1/normal] Lista com elementos repetidos misturados
    r = incr_list([2, 2, 3, 3, 2])
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 4, 4, 3]


def test_c9_r1():
    # [R1/normal] Lista com zero como elemento
    r = incr_list([0, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c10_r1():
    # [R1/normal] Lista com números negativos
    r = incr_list([-1, -5, -10])
    assert type(r).__name__ == 'list'
    assert r == [0, -4, -9]


def test_c11_r1():
    # [R1/normal] Lista mista com negativos, zero e positivos
    r = incr_list([-2, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [-1, 1, 3]


def test_c12_r1():
    # [R1/normal] Lista com números de dois dígitos
    r = incr_list([10, 99, 45])
    assert type(r).__name__ == 'list'
    assert r == [11, 100, 46]


def test_c13_r1():
    # [R1/normal] Lista com elementos de valores moderados
    r = incr_list([100, 200, 300])
    assert type(r).__name__ == 'list'
    assert r == [101, 201, 301]


def test_c14_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento a incrementar, resultado deve ser lista vazia
    r = incr_list([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Limite inferior de inteiro negativo: -1 deve virar 0
    r = incr_list([-1])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c16_r1():
    # [R1/fronteira] Transição de negativo para zero
    r = incr_list([-2, -1, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [-1, 0, 1, 2]


def test_c17_r1():
    # [R1/fronteira] Valor logo abaixo de zero e logo acima
    r = incr_list([0, -1])
    assert type(r).__name__ == 'list'
    assert r == [1, 0]


def test_c18_r1():
    # [R1/fronteira] Valores de fronteira de dígitos (9 e 10)
    r = incr_list([9, 10, 11])
    assert type(r).__name__ == 'list'
    assert r == [10, 11, 12]


def test_c19_r1():
    # [R1/fronteira] Valores de fronteira de centenas (99 e 100)
    r = incr_list([98, 99, 100])
    assert type(r).__name__ == 'list'
    assert r == [99, 100, 101]


def test_c20_r1():
    # [R1/normal] Lista com único zero
    r = incr_list([0])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c21_r1():
    # [R1/normal] Lista com valores repetidos alternados
    r = incr_list([1, 3, 1, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 2, 4, 2]
