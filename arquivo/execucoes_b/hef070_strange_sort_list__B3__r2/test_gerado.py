"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente de 4 elementos alterna mínimo e máximo
    r = strange_sort_list([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Todos os elementos iguais permanecem iguais
    r = strange_sort_list([5, 5, 5, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5, 5]


def test_c3_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    r = strange_sort_list([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento retorna o próprio elemento
    r = strange_sort_list([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: primeiro o mínimo, depois o máximo
    r = strange_sort_list([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c6_r1():
    # [R1/normal] Lista desordenada de 5 elementos distintos
    r = strange_sort_list([3, 1, 4, 5, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 2, 4, 3]


def test_c7_r1():
    # [R1/normal] Lista já em ordem decrescente
    r = strange_sort_list([4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 3]


def test_c8_r1():
    # [R1/normal] Lista com números negativos e positivos
    r = strange_sort_list([-3, 0, 2, -1])
    assert type(r).__name__ == 'list'
    assert r == [-3, 2, -1, 0]


def test_c9_r1():
    # [R1/normal] Lista com valores repetidos misturados
    r = strange_sort_list([2, 2, 1, 1, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 1, 3, 2, 2]


def test_c10_r1():
    # [R1/normal] Lista com zero e valores únicos
    r = strange_sort_list([0, 10, 5])
    assert type(r).__name__ == 'list'
    assert r == [0, 10, 5]


def test_c11_r1():
    # [R1/fronteira] Lista de três elementos com mínimo no fim
    r = strange_sort_list([9, 8, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 8]


def test_c12_r1():
    # [R1/fronteira] Lista de três elementos com máximo no início
    r = strange_sort_list([9, 1, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 5]


def test_c13_r1():
    # [R1/normal] Lista de 6 elementos com negativos
    r = strange_sort_list([-5, -1, -3, 0, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [-5, 4, -3, 2, -1, 0]


def test_c14_r1():
    # [R1/normal] Lista com mínimo e máximo repetidos
    r = strange_sort_list([1, 9, 1, 9, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 1, 9, 5]


def test_c15_r1():
    # [R1/fronteira] Lista de tamanho par com dois elementos iguais
    r = strange_sort_list([4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4]


def test_c16_r1():
    # [R1/normal] Lista de 7 elementos com tamanho ímpar
    r = strange_sort_list([7, 2, 6, 1, 5, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 2, 6, 3, 5, 4]


def test_c17_r1():
    # [R1/fronteira] Lista com valores zero e um
    r = strange_sort_list([1, 0, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 0, 1]


def test_c18_r1():
    # [R1/normal] Lista com apenas negativos
    r = strange_sort_list([-2, -8, -4])
    assert type(r).__name__ == 'list'
    assert r == [-8, -2, -4]


def test_c19_r1():
    # [R1/normal] Lista de 8 inteiros pequenos desordenados
    r = strange_sort_list([8, 3, 6, 1, 7, 2, 5, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 8, 2, 7, 3, 6, 4, 5]
