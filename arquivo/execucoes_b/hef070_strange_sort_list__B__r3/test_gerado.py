"""Testes gerados pela condição B (agente) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: alterna minimo e maximo restantes, comecando pelo minimo
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Todos os valores iguais: a ordem estranha devolve os mesmos valores
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_c3_r1():
    # [R1/fronteira] Lista vazia devolve lista vazia
    assert strange_sort_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um unico elemento devolve o proprio elemento
    assert strange_sort_list([7]) == [7]


def test_c5_r1():
    # [R1/normal] Lista com numero impar de elementos: termina no ultimo valor restante
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_c6_r1():
    # [R1/normal] Lista desordenada com negativos: minimo, maximo, minimo, maximo
    assert strange_sort_list([-5, 10, 0, -1, 7]) == [-5, 10, -1, 7, 0]


def test_c7_r1():
    # [R1/normal] Lista ja em ordem crescente e reorganizada na ordem estranha
    assert strange_sort_list([1, 2, 3, 4, 5, 6]) == [1, 6, 2, 5, 3, 4]


def test_c8_r1():
    # [R1/normal] Valores repetidos: a multiplicidade e preservada na ordem estranha
    assert strange_sort_list([2, 2, 1, 1, 3]) == [1, 3, 1, 2, 2]


def test_c9_r1():
    # [R1/fronteira] Lista de dois elementos: primeiro o minimo, depois o maximo
    assert strange_sort_list([9, 4]) == [4, 9]


def test_c10_r1():
    # [R1/normal] Valores grandes positivos e negativos com multiplicidade de ordem estranha
    assert strange_sort_list([10**30, -10**30, 0]) == [-10**30, 10**30, 0]
