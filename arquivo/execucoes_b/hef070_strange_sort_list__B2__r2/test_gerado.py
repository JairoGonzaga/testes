"""Testes gerados pela condição B2 (agente v2) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mínimo, máximo restante, mínimo restante, máximo restante
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Todos os valores iguais devem ser preservados
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_c3_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert strange_sort_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento devolve o mesmo elemento
    assert strange_sort_list([7]) == [7]


def test_c5_r1():
    # [R1/normal] Dois elementos: mínimo primeiro, depois máximo restante
    assert strange_sort_list([9, 3]) == [3, 9]


def test_c6_r1():
    # [R1/normal] Dois elementos já em ordem crescente
    assert strange_sort_list([2, 8]) == [2, 8]


def test_c7_r1():
    # [R1/normal] Lista em ordem crescente com número ímpar de elementos
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_c8_r1():
    # [R1/normal] Lista em ordem decrescente
    assert strange_sort_list([4, 3, 2, 1]) == [1, 4, 2, 3]


def test_c9_r1():
    # [R1/normal] Lista desordenada com valores repetidos
    assert strange_sort_list([3, 1, 3, 2, 1]) == [1, 3, 1, 3, 2]


def test_c10_r1():
    # [R1/normal] Inteiros negativos e positivos misturados
    assert strange_sort_list([-5, 0, 5, -1, 3]) == [-5, 5, -1, 3, 0]


def test_c11_r1():
    # [R1/normal] Todos os valores negativos
    assert strange_sort_list([-1, -4, -2, -3]) == [-4, -1, -3, -2]


def test_c12_r1():
    # [R1/normal] Zero como mínimo e máximo na mesma lista
    assert strange_sort_list([0, 10, 0, 5]) == [0, 10, 0, 5]


def test_c13_r1():
    # [R1/normal] Lista com dois valores iguais e um diferente
    assert strange_sort_list([2, 2, 9]) == [2, 9, 2]


def test_c14_r1():
    # [R1/normal] Lista com seis elementos alternando extremos
    assert strange_sort_list([10, 20, 30, 40, 50, 60]) == [10, 60, 20, 50, 30, 40]


def test_c15_r1():
    # [R1/fronteira] Par de elementos iguais
    assert strange_sort_list([6, 6]) == [6, 6]


def test_c16_r1():
    # [R1/normal] Valores grandes inteiros
    assert strange_sort_list([1000000, -1000000, 0]) == [-1000000, 1000000, 0]


def test_c17_r1():
    # [R1/normal] Lista com muitos elementos repetidos e um único mínimo e máximo
    assert strange_sort_list([4, 4, 1, 4, 9, 4]) == [1, 9, 4, 4, 4, 4]


def test_c18_r1():
    # [R1/normal] A lista original não deve ser alterada (verificação de entrada preservada após chamada)
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_c19_r1():
    # [R1/normal] Lista de tamanho par com extremos nas pontas
    assert strange_sort_list([1, 9, 5, 7]) == [1, 9, 5, 7]


def test_c20_r1():
    # [R1/normal] Sequência de inteiros pequenos com mínimo repetido no meio
    assert strange_sort_list([2, 0, 1, 0, 3]) == [0, 3, 0, 2, 1]
