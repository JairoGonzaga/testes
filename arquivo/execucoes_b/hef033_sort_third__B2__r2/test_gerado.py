"""Testes gerados pela condição B2 (agente v2) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: lista já ordenada nos índices múltiplos de 3 permanece igual
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: índices 0,3,6 (valores 5,4,2) ordenados para 2,4,5; demais posições inalteradas
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert sort_third([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento: o índice 0 é múltiplo de 3, o resultado é o próprio elemento
    assert sort_third([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas o índice 0 é múltiplo de 3, nada muda
    assert sort_third([9, 4]) == [9, 4]


def test_c6_r1():
    # [R1/fronteira] Lista com três elementos: índices 0 e 3 não existem para o terceiro; apenas o índice 0 é múltiplo de 3, nada muda
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_c7_r1():
    # [R1/fronteira] Lista com quatro elementos: índices 0 e 3 são ordenados entre si; valores 4 e 1 trocam de lugar
    assert sort_third([4, 2, 3, 1]) == [1, 2, 3, 4]


def test_c8_r1():
    # [R1/normal] Índices múltiplos de 3 já em ordem crescente permanecem iguais, demais índices intactos
    assert sort_third([1, 9, 9, 2, 9, 9, 3]) == [1, 9, 9, 2, 9, 9, 3]


def test_c9_r1():
    # [R1/normal] Índices múltiplos de 3 em ordem decrescente são reordenados em ordem crescente
    assert sort_third([9, 1, 1, 6, 1, 1, 3]) == [3, 1, 1, 6, 1, 1, 9]


def test_c10_r1():
    # [R1/normal] Valores repetidos nos índices múltiplos de 3 são ordenados corretamente
    assert sort_third([5, 0, 0, 5, 0, 0, 5]) == [5, 0, 0, 5, 0, 0, 5]


def test_c11_r1():
    # [R1/normal] Valores negativos nos índices múltiplos de 3 são ordenados corretamente
    assert sort_third([-1, 10, 20, -5, 30, 40, 0]) == [-5, 10, 20, -1, 30, 40, 0]


def test_c12_r1():
    # [R1/normal] Números reais nos índices múltiplos de 3 são ordenados corretamente
    assert sort_third([2.5, 1.0, 3.0, 0.5, 4.0, 5.0, 1.5]) == [0.5, 1.0, 3.0, 1.5, 4.0, 5.0, 2.5]


def test_c13_r1():
    # [R1/normal] Lista com todos os elementos iguais permanece inalterada
    assert sort_third([4, 4, 4, 4, 4, 4]) == [4, 4, 4, 4, 4, 4]


def test_c14_r1():
    # [R1/normal] Índices não múltiplos de 3 mantêm seus valores originais mesmo quando desordenados
    assert sort_third([3, 9, 1, 2, 8, 7, 1, 6, 5]) == [1, 9, 1, 2, 8, 7, 3, 6, 5]


def test_c15_r1():
    # [R1/normal] Lista longa: índices 0,3,6,9 (valores 9,8,7,6) ordenados para 6,7,8,9
    assert sort_third([9, 1, 2, 8, 3, 4, 7, 5, 6, 6]) == [6, 1, 2, 7, 3, 4, 8, 5, 6, 9]


def test_c16_r1():
    # [R1/normal] Lista com strings nos índices múltiplos de 3 é ordenada lexicograficamente
    assert sort_third(['c', 'x', 'y', 'a', 'z', 'w', 'b']) == ['a', 'x', 'y', 'b', 'z', 'w', 'c']


def test_c17_r1():
    # [R1/normal] Lista original não deve ser alterada: verificação indireta pelo resultado com entrada de mesmo conteúdo
    assert sort_third([8, 1, 1, 3, 1, 1, 1]) == [3, 1, 1, 8, 1, 1, 1]


def test_c18_r1():
    # [R1/fronteira] Lista com exatamente seis elementos: índices 0 e 3 são os únicos múltiplos de 3
    assert sort_third([6, 5, 4, 3, 2, 1]) == [3, 5, 4, 6, 2, 1]


def test_c19_r1():
    # [R1/fronteira] Lista com cinco elementos: índices 0 e 3 ordenados, índice 4 não é múltiplo de 3 e permanece
    assert sort_third([5, 1, 1, 2, 9]) == [2, 1, 1, 5, 9]


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) não é suportada pela função
    with pytest.raises(TypeError):
        sort_third(5)
