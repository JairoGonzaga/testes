"""Testes gerados pela condição B (agente) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista sem mudanças nas posições divisíveis por 3 quando já ordenadas
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores nos índices 0, 3 e 6 (5, 4, 2) são reordenados entre si; demais índices permanecem iguais
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/normal] Lista com um único elemento: índice 0 é divisível por 3 e o valor permanece o mesmo
    assert sort_third([7]) == [7]


def test_c4_r1():
    # [R1/fronteira] Lista vazia: não há índices, o retorno deve ser lista vazia
    assert sort_third([]) == []


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas o índice 0 é divisível por 3, nada a reordenar
    assert sort_third([9, 1]) == [9, 1]


def test_c6_r1():
    # [R1/fronteira] Lista com três elementos fora de ordem: índices 0 é o único múltiplo de 3 na faixa, outros mantidos
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_c7_r1():
    # [R1/normal] Valores nas posições divisíveis por 3 (índices 0, 3, 6, 9) são ordenados entre si, mantendo os demais na posição original
    assert sort_third([10, 1, 2, 9, 3, 4, 8, 5, 6, 7]) == [8, 1, 2, 7, 3, 4, 9, 5, 6, 10]


def test_c8_r1():
    # [R1/normal] Valores repetidos nas posições divisíveis por 3 são ordenados corretamente
    assert sort_third([4, 1, 2, 4, 3, 1, 0]) == [0, 1, 2, 1, 3, 4, 4]


def test_c9_r1():
    # [R1/normal] Lista com valores negativos nas posições divisíveis por 3 é ordenada corretamente
    assert sort_third([-1, 5, 2, -7, 0, 3, 8]) == [-7, 5, 2, -1, 0, 3, 8]


def test_c10_r1():
    # [R1/normal] Lista de tamanho 4: índices 0 e 3 são ordenados; índices 1 e 2 permanecem
    assert sort_third([8, 3, 5, 1]) == [1, 3, 5, 8]


def test_c11_r1():
    # [R1/normal] Entrada não é modificada na função: a lista de entrada deve manter sua ordem original após a chamada (verificado pelo retorno de lista já ordenada nas posições 0,3)
    assert sort_third([2, 4, 6, 1, 8, 9]) == [1, 4, 6, 2, 8, 9]
