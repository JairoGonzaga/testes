"""Testes gerados pela condição B (agente) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista sem alteração nas posições não múltiplas de 3 e com ordenação das posições múltiplas de 3 (lista pequena, sem nada a reordenar)
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores nos índices 0, 3 e 6 (5, 4, 2) são reordenados para 2, 4, 5; demais posições permanecem iguais
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/normal] Valores nas posições múltiplas de 3 são ordenados em ordem crescente, mesmo que estejam em ordem decrescente na entrada
    assert sort_third([9, 1, 1, 8, 1, 1, 3, 1, 1]) == [3, 1, 1, 8, 1, 1, 9, 1, 1]


def test_c4_r1():
    # [R1/normal] Posições não múltiplas de 3 permanecem idênticas mesmo quando seus valores estão fora de ordem
    assert sort_third([1, 9, 7, 2, 8, 6, 3, 5, 4]) == [1, 9, 7, 2, 8, 6, 3, 5, 4]


def test_c5_r1():
    # [R1/fronteira] Lista vazia: não há índices, retorna lista vazia
    assert sort_third([]) == []


def test_c6_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0, múltiplo de 3): permanece igual
    assert sort_third([7]) == [7]


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos (apenas índice 0 é múltiplo de 3): nada é reordenado
    assert sort_third([4, 2]) == [4, 2]


def test_c8_r1():
    # [R1/fronteira] Lista com três elementos: apenas o índice 0 é múltiplo de 3, portanto a lista é retornada inalterada
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_c9_r1():
    # [R1/fronteira] Lista com quatro elementos: índices 0 e 3 são múltiplos de 3 e seus valores são ordenados entre si
    assert sort_third([4, 0, 0, 1]) == [1, 0, 0, 4]


def test_c10_r1():
    # [R1/normal] Valores repetidos nas posições múltiplas de 3 são ordenados mantendo a multiplicidade
    assert sort_third([2, 5, 5, 2, 1, 1, 2]) == [2, 5, 5, 2, 1, 1, 2]


def test_c11_r1():
    # [R1/normal] Números negativos nas posições múltiplas de 3 são ordenados corretamente
    assert sort_third([0, 1, 2, -3, 4, 5, -1]) == [-3, 1, 2, -1, 4, 5, 0]


def test_c12_r1():
    # [R1/invalida] Entrada que não é lista: a função não deve aceitar valores escalares
    with pytest.raises(TypeError):
        sort_third(5)
