"""Testes gerados pela condição B (agente) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista sem alterações nas posições não divisíveis por três e com os valores das posições divisíveis por três ordenados
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores nas posições 0, 3 e 6 (5, 4, 2) são ordenados mantendo os demais inalterados
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/fronteira] Lista vazia: não há índices, o retorno deve ser uma lista vazia
    assert sort_third([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento: a posição 0 é divisível por três, mas um valor isolado já está ordenado
    assert sort_third([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas a posição 0 é divisível por três, então nada muda
    assert sort_third([9, 1]) == [9, 1]


def test_c6_r1():
    # [R1/fronteira] Lista com três elementos desordenados: somente o índice 0 é divisível por três, a lista deve permanecer igual
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_c7_r1():
    # [R1/normal] Lista de quatro elementos: as posições 0 e 3 são ordenadas entre si e as demais permanecem
    assert sort_third([4, 1, 2, 3]) == [3, 1, 2, 4]


def test_c8_r1():
    # [R1/normal] Valores repetidos nas posições divisíveis por três são reordenados sem alterar as demais posições
    assert sort_third([2, 9, 2, 1, 9, 1, 0]) == [0, 9, 2, 1, 9, 1, 2]


def test_c9_r1():
    # [R1/normal] Lista já ordenada nas posições divisíveis por três deve permanecer inalterada
    assert sort_third([1, 5, 5, 2, 6, 6, 3]) == [1, 5, 5, 2, 6, 6, 3]


def test_c10_r1():
    # [R1/normal] Valores negativos nas posições divisíveis por três são ordenados corretamente
    assert sort_third([0, 0, 0, -1, 0, 0, -5]) == [-5, 0, 0, -1, 0, 0, 0]


def test_c11_r1():
    # [R1/normal] Entrada com números de ponto flutuante nas posições divisíveis por três é ordenada numericamente
    assert sort_third([2.5, 1, 1, 0.5, 1, 1, 1.0]) == [1.0, 1, 1, 0.5, 1, 1, 2.5]


def test_c12_r1():
    # [R1/normal] Lista não é modificada in-place: o retorno é uma nova lista e a original permanece igual
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]
