"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente de 4 elementos alterna min, max, min, max restante
    r = strange_sort_list([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Todos os elementos iguais: resultado deve ser idêntico à entrada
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
    # [R1/fronteira] Lista com dois elementos: mínimo primeiro, depois máximo restante
    r = strange_sort_list([9, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 9]


def test_c6_r1():
    # [R1/normal] Lista em ordem decrescente de 4 elementos
    r = strange_sort_list([4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 3]


def test_c7_r1():
    # [R1/normal] Lista desordenada de 5 elementos distintos
    r = strange_sort_list([3, 1, 4, 5, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 2, 4, 3]


def test_c8_r1():
    # [R1/normal] Lista com números negativos e positivos
    r = strange_sort_list([-2, 5, 0, -7, 3])
    assert type(r).__name__ == 'list'
    assert r == [-7, 5, -2, 3, 0]


def test_c9_r1():
    # [R1/normal] Lista com duplicatas e valores distintos misturados
    r = strange_sort_list([2, 2, 1, 1, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 1, 2, 2]


def test_c10_r1():
    # [R1/fronteira] Lista com zero como único mínimo
    r = strange_sort_list([0, 4, 2])
    assert type(r).__name__ == 'list'
    assert r == [0, 4, 2]


def test_c11_r1():
    # [R1/fronteira] Lista com valores negativos apenas
    r = strange_sort_list([-1, -5, -3])
    assert type(r).__name__ == 'list'
    assert r == [-5, -1, -3]


def test_c12_r1():
    # [R1/normal] Lista de 6 elementos com alternância mínimo/máximo em sequência
    r = strange_sort_list([10, 20, 30, 40, 50, 60])
    assert type(r).__name__ == 'list'
    assert r == [10, 60, 20, 50, 30, 40]


def test_c13_r1():
    # [R1/fronteira] Duas ocorrências do mínimo e do máximo em lista de tamanho 3
    r = strange_sort_list([1, 1, 9])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 1]


def test_c14_r1():
    # [R1/normal] Lista com elemento repetido no meio e extremos distintos
    r = strange_sort_list([6, 2, 2, 8])
    assert type(r).__name__ == 'list'
    assert r == [2, 8, 2, 6]


def test_c15_r1():
    # [R1/fronteira] Lista de tamanho 3 com valores distintos
    r = strange_sort_list([3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2]


def test_c16_r1():
    # [R1/normal] Lista com valores grandes distintos
    r = strange_sort_list([100, -100, 50, 0])
    assert type(r).__name__ == 'list'
    assert r == [-100, 100, 0, 50]


def test_c17_r1():
    # [R1/fronteira] Par de elementos iguais
    r = strange_sort_list([4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4]


def test_c18_r1():
    # [R1/normal] Lista de 7 elementos com mínimo e máximo no meio da sequência original
    r = strange_sort_list([5, 1, 7, 3, 9, 2, 6])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 2, 7, 3, 6, 5]
