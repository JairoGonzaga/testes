"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de tamanho 3, nenhuma posição fora do padrão a reordenar
    r = sort_third([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lista de tamanho 7 com reordenamento dos índices 0, 3 e 6
    r = sort_third([5, 6, 3, 4, 8, 9, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente: índices múltiplos de 3 devem ficar em ordem crescente
    r = sort_third([9, 8, 7, 6, 5, 4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 8, 7, 6, 5, 4, 9, 2, 1]


def test_c4_r1():
    # [R1/normal] Lista já ordenada: resultado deve ser idêntico à entrada
    r = sort_third([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4, 5, 6]


def test_c5_r1():
    # [R1/normal] Valores repetidos nas posições múltiplas de 3
    r = sort_third([3, 1, 3, 2, 3, 0])
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 3, 3, 3, 0]


def test_c6_r1():
    # [R1/normal] Números negativos misturados nas posições múltiplas de 3
    r = sort_third([-1, 4, -5, 2, 0, 7, -3])
    assert type(r).__name__ == 'list'
    assert r == [-3, 4, -5, -1, 0, 7, 2]


def test_c7_r1():
    # [R1/normal] Lista de tamanho 4: posições 0 e 3 devem ser ordenadas entre si
    r = sort_third([8, 1, 2, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 1, 2, 8]


def test_c8_r1():
    # [R1/normal] Lista com apenas dois elementos: nenhuma posição múltipla de 3 além do índice 0
    r = sort_third([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c9_r1():
    # [R1/normal] Strings nas posições múltiplas de 3 para verificar ordenação lexicográfica
    r = sort_third(['c', 'x', 'a', 'y', 'b', 'z'])
    assert type(r).__name__ == 'list'
    assert r == ['c', 'x', 'a', 'y', 'b', 'z']


def test_c10_r1():
    # [R1/normal] Valores em ponto flutuante nas posições múltiplas de 3
    r = sort_third([2.5, 1.0, 0.5, 3.0, 4.0, 1.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([2.5, 1.0, 0.5, 3.0, 4.0, 1.5], rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Lista vazia: deve retornar lista vazia
    r = sort_third([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0, múltiplo de 3)
    r = sort_third([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c13_r1():
    # [R1/fronteira] Lista de tamanho 3: limite em que o índice 3 ainda não existe
    r = sort_third([3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 2, 1]


def test_c14_r1():
    # [R1/fronteira] Lista de tamanho 4: primeiro caso em que o índice 3 entra no reordenamento
    r = sort_third([4, 9, 8, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 8, 4]


def test_c15_r1():
    # [R1/fronteira] Lista de tamanho 6: último índice múltiplo de 3 é 3, índice 5 não entra
    r = sort_third([6, 5, 4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 4, 6, 2, 1]


def test_c16_r1():
    # [R1/fronteira] Lista de tamanho 7: primeiro caso com os índices 0, 3 e 6 todos presentes
    r = sort_third([7, 1, 1, 6, 1, 1, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 1, 1, 6, 1, 1, 7]


def test_c17_r1():
    # [R1/fronteira] Lista com valores iguais em todas as posições
    r = sort_third([5, 5, 5, 5, 5, 5, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5, 5, 5, 5, 5]


def test_c18_r1():
    # [R1/fronteira] Zero e negativos como menor valor nas posições múltiplas de 3
    r = sort_third([0, -2, 1, -1, 2, 3, -3])
    assert type(r).__name__ == 'list'
    assert r == [-3, -2, 1, -1, 2, 3, 0]


def test_c21_r1():
    # [R1/normal] Lista de tamanho 10 com índices 0, 3, 6 e 9 a reordenar
    r = sort_third([10, 2, 3, 9, 5, 6, 1, 8, 7, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4, 5, 6, 9, 8, 7, 10]


def test_c22_r1():
    # [R1/normal] Lista de tamanho 8 com valores desordenados nas posições 0, 3 e 6
    r = sort_third([9, 0, 0, 2, 0, 0, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 0, 2, 0, 0, 9, 0]


def test_c23_r1():
    # [R1/normal] Lista com valores muito próximos nas posições múltiplas de 3
    r = sort_third([1, 1, 1, 0, 1, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 1, 0, 1, 1, 1]


def test_c24_r1():
    # [R1/normal] Lista com inteiros grandes nas posições múltiplas de 3
    r = sort_third([1000, 1, 1, 50, 1, 1, 200])
    assert type(r).__name__ == 'list'
    assert r == [50, 1, 1, 200, 1, 1, 1000]
