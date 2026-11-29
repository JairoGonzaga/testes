"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com lista de tamanho ímpar, pares já ordenados nas posições pares
    r = sort_even([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: posições pares [5,3] devem ser ordenadas para [3,5], ímpares preservadas
    r = sort_even([5, 6, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/normal] Posições pares em ordem decrescente, deve ficar crescente; ímpares iguais
    r = sort_even([9, 1, 7, 2, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [5, 1, 7, 2, 9, 3]


def test_c4_r1():
    # [R1/normal] Valores repetidos nas posições pares
    r = sort_even([4, 0, 4, 0, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 4, 0, 4, 0]


def test_c5_r1():
    # [R1/normal] Números negativos nas posições pares
    r = sort_even([-1, 8, -5, 3, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [-5, 8, -1, 3, 0, 2]


def test_c6_r1():
    # [R1/normal] Lista já ordenada nas posições pares não deve mudar
    r = sort_even([1, 9, 2, 8, 3, 7])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 2, 8, 3, 7]


def test_c7_r1():
    # [R1/normal] Valores de ponto flutuante nas posições pares
    r = sort_even([2.5, 1.0, 0.5, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 1.0, 2.5, 3.0], rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Strings nas posições pares ordenadas lexicograficamente
    r = sort_even(['c', 'x', 'a', 'y', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'x', 'b', 'y', 'c']


def test_c9_r1():
    # [R1/normal] Mistura de inteiros pequenos com duplicatas e negativos
    r = sort_even([3, -2, 3, 5, -7, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [-7, -2, 0, 5, 3, 1, 3]


def test_c10_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    r = sort_even([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento (posição par apenas)
    r = sort_even([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos: apenas a posição 0 é par
    r = sort_even([9, 4])
    assert type(r).__name__ == 'list'
    assert r == [9, 4]


def test_c13_r1():
    # [R1/fronteira] Lista com dois elementos em ordem decrescente nas posições pares (índice ímpar não muda)
    r = sort_even([4, 1])
    assert type(r).__name__ == 'list'
    assert r == [4, 1]


def test_c14_r1():
    # [R1/fronteira] Lista com três elementos, último índice par (2) é ordenado com o primeiro
    r = sort_even([6, 5, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 6]


def test_c15_r1():
    # [R1/fronteira] Lista com apenas um elemento ímpar em posição não-par após par, quatro elementos
    r = sort_even([3, 1, 2, 0])
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 3, 0]


def test_c16_r1():
    # [R1/fronteira] Todos os elementos pares iguais: nada muda
    r = sort_even([2, 5, 2, 6, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 2, 6, 2]


def test_c17_r1():
    # [R1/fronteira] Lista longa de tamanho par com posições pares em ordem inversa
    r = sort_even([8, 1, 6, 2, 4, 3, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 4, 2, 6, 3, 8, 4]


def test_c18_r1():
    # [R1/fronteira] Valores zero e negativos misturados nas posições pares
    r = sort_even([0, 0, -1, 0, -3])
    assert type(r).__name__ == 'list'
    assert r == [-3, 0, -1, 0, 0]


def test_c21_r1():
    # [R1/normal] Passagem por kwargs com o nome do parâmetro l
    r = sort_even(l=[4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 4, 1]


def test_c22_r1():
    # [R1/normal] Lista de tuplas nas posições pares ordenadas pela ordem natural
    r = sort_even([(2, 'b'), 0, (1, 'a'), 9])
    assert type(r).__name__ == 'list'
    assert r == [(1, 'a'), 0, (2, 'b'), 9]
