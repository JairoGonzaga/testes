"""Testes gerados pela condição B2 (agente v2) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: lista já ordenada nas posições divisíveis por 3 permanece igual
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: índices 0,3,6 (5,4,2) ordenados para (2,4,5); demais índices inalterados
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert sort_third([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0 é divisível por 3) é retornada inalterada
    assert sort_third([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas índice 0 é divisível por 3, nada a ordenar, retorno idêntico
    assert sort_third([9, 1]) == [9, 1]


def test_c6_r1():
    # [R1/fronteira] Lista com três elementos: apenas índice 0 é divisível por 3, retorno idêntico mesmo fora de ordem
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_c7_r1():
    # [R1/fronteira] Lista com quatro elementos: índices 0 e 3 são divisíveis por 3 e devem ser trocados para ordem crescente
    assert sort_third([4, 2, 3, 1]) == [1, 2, 3, 4]


def test_c8_r1():
    # [R1/normal] Posições não divisíveis por 3 (1,2,4,5) são mantidas exatamente, mesmo fora de ordem
    assert sort_third([1, 9, 8, 2, 7, 6]) == [1, 9, 8, 2, 7, 6]


def test_c9_r1():
    # [R1/normal] Valores nas posições divisíveis por 3 são ordenados em ordem crescente (índices 0,3,6,9 com valores 9,7,5,3)
    assert sort_third([9, 0, 0, 7, 0, 0, 5, 0, 0, 3]) == [3, 0, 0, 5, 0, 0, 7, 0, 0, 9]


def test_c10_r1():
    # [R1/normal] Valores repetidos nas posições divisíveis por 3 são ordenados corretamente
    assert sort_third([3, 1, 1, 3, 2, 2, 1, 4]) == [1, 1, 1, 3, 2, 2, 3, 4]


def test_c11_r1():
    # [R1/normal] Números negativos nas posições divisíveis por 3 são ordenados corretamente
    assert sort_third([0, 5, 5, -1, 5, 5, -7]) == [-7, 5, 5, -1, 5, 5, 0]


def test_c12_r1():
    # [R1/normal] Lista já ordenada nas posições divisíveis por 3 e com demais posições em ordem arbitrária permanece igual
    assert sort_third([1, 8, 8, 2, 3, 3, 4]) == [1, 8, 8, 2, 3, 3, 4]


def test_c13_r1():
    # [R1/normal] Lista ordenada em ordem decrescente: posições divisíveis por 3 são reordenadas para crescente
    assert sort_third([30, 0, 0, 20, 0, 0, 10]) == [10, 0, 0, 20, 0, 0, 30]


def test_c14_r1():
    # [R1/normal] Entrada não é modificada indevidamente: resultado tem mesmo tamanho que a entrada
    assert sort_third([5, 6, 3, 4, 8, 9, 2, 1, 0, 11]) == [2, 6, 3, 4, 8, 9, 5, 1, 0, 11]


def test_c15_r1():
    # [R1/normal] Lista com valores float nas posições divisíveis por 3 é ordenada
    assert sort_third([2.5, 1.0, 0.5, 1.5, 3.0, 0.0, 0.1]) == [0.1, 1.0, 0.5, 1.5, 2.5, 0.0, 3.0]


def test_c16_r1():
    # [R1/normal] Lista de strings: posições divisíveis por 3 são ordenadas lexicograficamente
    assert sort_third(['c', 'x', 'y', 'b', 'z', 'w', 'a']) == ['a', 'x', 'y', 'b', 'z', 'w', 'c']


def test_c17_r1():
    # [R1/normal] Lista longa (12 elementos) com índices 0,3,6,9 reordenados e demais preservados
    assert sort_third([8, 1, 2, 6, 5, 4, 3, 7, 9, 0, 11, 10]) == [0, 1, 2, 3, 5, 4, 6, 7, 8, 9, 11, 10]


def test_c18_r1():
    # [R1/normal] Todos os valores iguais: retorno idêntico à entrada
    assert sort_third([4, 4, 4, 4, 4, 4]) == [4, 4, 4, 4, 4, 4]


def test_c19_r1():
    # [R1/fronteira] Lista com exatamente 3 posições divisíveis (índices 0,3,6) em lista de 7 elementos, ordenação do mínimo ao máximo
    assert sort_third([3, 0, 0, 2, 0, 0, 1]) == [1, 0, 0, 2, 0, 0, 3]


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista (None) não é suportada: deve levantar exceção
    with pytest.raises(TypeError):
        sort_third(None)
