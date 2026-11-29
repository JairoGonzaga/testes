"""Testes gerados pela condição B (agente) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: alterna mínimo e máximo dos restantes (lista de 4 elementos)
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos iguais permanecem iguais
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_c3_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert strange_sort_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento retorna o próprio elemento
    assert strange_sort_list([7]) == [7]


def test_c5_r1():
    # [R1/normal] Lista de 2 elementos: mínimo primeiro, depois máximo do restante
    assert strange_sort_list([9, 3]) == [3, 9]


def test_c6_r1():
    # [R1/normal] Lista de 3 elementos em ordem decrescente: mínimo, máximo, restante
    assert strange_sort_list([3, 2, 1]) == [1, 3, 2]


def test_c7_r1():
    # [R1/normal] Lista desordenada com valores negativos e repetidos
    assert strange_sort_list([-2, 5, 0, -2, 8, 3]) == [-2, 8, -2, 5, 0, 3]


def test_c8_r1():
    # [R1/normal] Lista já ordenada crescente de 5 elementos segue o padrão mín/máx alternado
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]
