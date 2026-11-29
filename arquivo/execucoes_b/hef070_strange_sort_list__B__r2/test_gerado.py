"""Testes gerados pela condição B (agente) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de 4 inteiros distintos segue ordem min, max, min, max restantes
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos iguais permanecem iguais
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_c3_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert strange_sort_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento retorna o mesmo elemento
    assert strange_sort_list([7]) == [7]


def test_c5_r1():
    # [R1/normal] Lista de 5 elementos alterna min, max, min, max, ... sobre os restantes
    assert strange_sort_list([9, 1, 8, 2, 7]) == [1, 9, 2, 8, 7]


def test_c6_r1():
    # [R1/normal] Lista de 3 elementos: min, max e depois o restante
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_c7_r1():
    # [R1/normal] Lista desordenada com valores negativos
    assert strange_sort_list([-3, 0, -1, 4]) == [-3, 4, -1, 0]


def test_c8_r1():
    # [R1/normal] Lista com elementos repetidos e distintos misturados
    assert strange_sort_list([2, 2, 1, 1]) == [1, 2, 1, 2]
