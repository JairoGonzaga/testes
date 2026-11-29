"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente de 4 inteiros distintos gera ordem min, max, min, max...
    r = strange_sort_list([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Todos os valores iguais: resultado deve ser idêntico à entrada
    r = strange_sort_list([5, 5, 5, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5, 5]


def test_c3_r1():
    # [R1/fronteira] Lista vazia: retorno deve ser lista vazia
    r = strange_sort_list([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento: retorno é o próprio elemento
    r = strange_sort_list([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos distintos: mínimo primeiro, depois máximo
    r = strange_sort_list([9, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 9]


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos iguais
    r = strange_sort_list([4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4]


def test_c7_r1():
    # [R1/normal] Lista já em ordem decrescente, 4 elementos distintos
    r = strange_sort_list([4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 3]


def test_c8_r1():
    # [R1/normal] Lista desordenada de 5 elementos com valores distintos
    r = strange_sort_list([10, 2, 7, 5, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 10, 2, 7, 5]


def test_c9_r1():
    # [R1/normal] Lista de 5 elementos ímpar (último elemento fica sozinho no final)
    r = strange_sort_list([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 2, 4, 3]


def test_c10_r1():
    # [R1/normal] Valores repetidos misturados com distintos
    r = strange_sort_list([2, 2, 1, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 3, 2]


def test_c11_r1():
    # [R1/normal] Inteiros negativos e positivos misturados
    r = strange_sort_list([-3, 0, 4, -1])
    assert type(r).__name__ == 'list'
    assert r == [-3, 4, -1, 0]


def test_c12_r1():
    # [R1/normal] Todos os inteiros negativos
    r = strange_sort_list([-5, -9, -1, -4])
    assert type(r).__name__ == 'list'
    assert r == [-9, -1, -5, -4]


def test_c13_r1():
    # [R1/normal] Zero presente junto de positivos e negativos
    r = strange_sort_list([0, 3, -2])
    assert type(r).__name__ == 'list'
    assert r == [-2, 3, 0]


def test_c14_r1():
    # [R1/fronteira] Mínimo e máximo aparecem repetidos
    r = strange_sort_list([1, 9, 1, 9])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 1, 9]


def test_c15_r1():
    # [R1/normal] Lista com 6 elementos distintos, sequência alternada completa
    r = strange_sort_list([6, 1, 5, 2, 4, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 6, 2, 5, 3, 4]


def test_c16_r1():
    # [R1/normal] Lista com apenas dois valores distintos, cada um repetido
    r = strange_sort_list([8, 3, 8, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 8, 3, 8]


def test_c17_r1():
    # [R1/normal] Lista de 3 elementos distintos desordenados
    r = strange_sort_list([2, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2]


def test_c18_r1():
    # [R1/normal] Lista de 7 elementos, verifica alternância até o fim
    r = strange_sort_list([7, 1, 6, 2, 5, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 2, 6, 3, 5, 4]


def test_c19_r1():
    # [R1/fronteira] Valores grandes limite (inteiros de magnitude alta)
    r = strange_sort_list([1000000, -1000000, 0])
    assert type(r).__name__ == 'list'
    assert r == [-1000000, 1000000, 0]
