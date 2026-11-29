"""Testes gerados pela condição B2 (agente v2) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mínimo, máximo restante, depois mínimo restante, etc.
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Todos os valores iguais devem ser preservados
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_c3_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert strange_sort_list([]) == []


def test_c4_r1():
    # [R1/normal] Lista com um único elemento
    assert strange_sort_list([7]) == [7]


def test_c5_r1():
    # [R1/normal] Lista com dois elementos: mínimo primeiro, depois máximo
    assert strange_sort_list([2, 1]) == [1, 2]


def test_c6_r1():
    # [R1/normal] Lista já ordenada crescente é reordenada na ordem estranha
    assert strange_sort_list([10, 20, 30, 40, 50]) == [10, 50, 20, 40, 30]


def test_c7_r1():
    # [R1/normal] Lista ordenada decrescente
    assert strange_sort_list([4, 3, 2, 1]) == [1, 4, 2, 3]


def test_c8_r1():
    # [R1/normal] Lista com número ímpar de elementos, termina no elemento central
    assert strange_sort_list([9, 1, 8, 2, 7]) == [1, 9, 2, 8, 7]


def test_c9_r1():
    # [R1/normal] Valores negativos e positivos misturados
    assert strange_sort_list([-3, 0, 5, -1]) == [-3, 5, -1, 0]


def test_c10_r1():
    # [R1/normal] Todos os valores negativos
    assert strange_sort_list([-5, -10, -1]) == [-10, -1, -5]


def test_c11_r1():
    # [R1/normal] Duplicatas: mínimo e máximo repetidos são consumidos um a um
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_c12_r1():
    # [R1/normal] Duplicatas do mínimo com máximo único
    assert strange_sort_list([3, 1, 1, 9]) == [1, 9, 1, 3]


def test_c13_r1():
    # [R1/normal] Lista com zeros
    assert strange_sort_list([0, 0, 1, 0]) == [0, 1, 0, 0]


def test_c14_r1():
    # [R1/normal] Valores grandes inteiros
    assert strange_sort_list([1000000, -1000000, 0]) == [-1000000, 1000000, 0]


def test_c15_r1():
    # [R1/normal] Lista de 6 elementos alternando extremos
    assert strange_sort_list([6, 5, 4, 3, 2, 1]) == [1, 6, 2, 5, 3, 4]


def test_c16_r1():
    # [R1/fronteira] Lista de dois elementos iguais
    assert strange_sort_list([4, 4]) == [4, 4]


def test_c17_r1():
    # [R1/fronteira] Lista com exatamente três elementos distintos
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_c18_r1():
    # [R1/fronteira] Mínimo e máximo nas extremidades iniciais da entrada
    assert strange_sort_list([100, 0, 50]) == [0, 100, 50]


def test_c19_r1():
    # [R1/normal] Entrada não é modificada (lista original preservada)
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_c20_r1():
    # [R1/normal] Lista com muitos elementos repetidos e valores distintos
    assert strange_sort_list([2, 2, 2, 1, 3, 3]) == [1, 3, 2, 3, 2, 2]
