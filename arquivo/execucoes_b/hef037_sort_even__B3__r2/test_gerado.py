"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com lista ímpar de 3 elementos; pares [1,3] já ordenados
    r = sort_even([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com 4 elementos; índices pares [5,3] devem ser ordenados para [3,5]
    r = sort_even([5, 6, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/normal] Lista desordenada nos índices pares, valores ímpares preservados
    r = sort_even([9, 1, 4, 2, 7, 3])
    assert type(r).__name__ == 'list'
    assert r == [4, 1, 7, 2, 9, 3]


def test_c4_r1():
    # [R1/normal] Índices pares já ordenados; a lista deve permanecer inalterada
    r = sort_even([1, 9, 2, 8, 3, 7])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 2, 8, 3, 7]


def test_c5_r1():
    # [R1/normal] Índices pares em ordem decrescente devem ser reordenados crescentemente
    r = sort_even([7, 5, 4, 3, 1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 4, 3, 7, 1]


def test_c6_r1():
    # [R1/normal] Valores repetidos nas posições pares
    r = sort_even([3, 0, 3, 0, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 3, 0, 3, 0]


def test_c7_r1():
    # [R1/normal] Números negativos nas posições pares
    r = sort_even([0, 5, -3, 2, -8, 1])
    assert type(r).__name__ == 'list'
    assert r == [-8, 5, -3, 2, 0, 1]


def test_c8_r1():
    # [R1/normal] Lista com valores de ponto flutuante
    r = sort_even([2.5, 1.0, 0.5, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 1.0, 2.5, 3.0], rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Lista de strings: índices pares ordenados lexicograficamente
    r = sort_even(['c', 'x', 'a', 'y', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'x', 'b', 'y', 'c']


def test_c10_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    r = sort_even([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0 par) permanece igual
    r = sort_even([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos: apenas índice 0 é par, nada muda
    r = sort_even([9, 1])
    assert type(r).__name__ == 'list'
    assert r == [9, 1]


def test_c13_r1():
    # [R1/fronteira] Lista com dois elementos fora de ordem nos índices pares (apenas índice 0)
    r = sort_even([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c14_r1():
    # [R1/fronteira] Lista de tamanho ímpar onde o último elemento (índice par) é o menor
    r = sort_even([5, 0, 4, 0, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 0, 4, 0, 5]


def test_c15_r1():
    # [R1/fronteira] Lista de tamanho par onde o último índice é ímpar e deve ficar intacto
    r = sort_even([4, 9, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 9, 4, 1]


def test_c16_r1():
    # [R1/fronteira] Todos os elementos iguais: resultado idêntico à entrada
    r = sort_even([7, 7, 7, 7, 7])
    assert type(r).__name__ == 'list'
    assert r == [7, 7, 7, 7, 7]


def test_c17_r1():
    # [R1/fronteira] Lista com apenas elementos de índice par ordenáveis em pares de tamanho 2
    r = sort_even([8, 3])
    assert type(r).__name__ == 'list'
    assert r == [8, 3]


def test_c18_r1():
    # [R1/fronteira] Lista de tamanho 6 com todos os pares invertidos (valor máximo primeiro)
    r = sort_even([6, 1, 5, 2, 4, 3])
    assert type(r).__name__ == 'list'
    assert r == [4, 1, 5, 2, 6, 3]
