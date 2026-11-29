"""Testes gerados pela condição B2 (agente v2) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de 3 elementos permanece igual, pois os índices pares (0 e 2) já estão ordenados
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: índices pares [5,3] são ordenados para [3,5], índices ímpares (6,4) permanecem
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert sort_even([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento (apenas índice par 0) é devolvida inalterada
    assert sort_even([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas o índice par 0 existe, nada muda
    assert sort_even([9, 2]) == [9, 2]


def test_c6_r1():
    # [R1/normal] Lista com dois elementos fora de ordem nos índices pares: somente um índice par, portanto permanece igual
    assert sort_even([4, 1]) == [4, 1]


def test_c7_r1():
    # [R1/normal] Três elementos em ordem decrescente: índices pares (0 e 2) são reordenados
    assert sort_even([3, 9, 1]) == [1, 9, 3]


def test_c8_r1():
    # [R1/normal] Índices ímpares permanecem exatamente iguais mesmo quando estão desordenados
    assert sort_even([8, 7, 6, 5, 4, 3]) == [4, 7, 6, 5, 8, 3]


def test_c9_r1():
    # [R1/normal] Lista com 5 elementos: índices pares 0,2,4 (valores 5,2,9) são ordenados para 2,5,9
    assert sort_even([5, 1, 2, 8, 9]) == [2, 1, 5, 8, 9]


def test_c10_r1():
    # [R1/normal] Valores pares repetidos nos índices pares são ordenados mantendo a multiplicidade
    assert sort_even([2, 0, 2, 0, 1, 0]) == [1, 0, 2, 0, 2, 0]


def test_c11_r1():
    # [R1/normal] Todos os elementos iguais: resultado idêntico à entrada
    assert sort_even([4, 4, 4, 4]) == [4, 4, 4, 4]


def test_c12_r1():
    # [R1/normal] Números negativos nos índices pares são ordenados corretamente
    assert sort_even([3, -1, -5, 0]) == [-5, -1, 3, 0]


def test_c13_r1():
    # [R1/normal] Lista com zeros e negativos misturados nos índices pares
    assert sort_even([0, 10, -2, 20, 5, 30]) == [-2, 10, 0, 20, 5, 30]


def test_c14_r1():
    # [R1/normal] Lista com 6 elementos e índices pares já ordenados: nada muda
    assert sort_even([1, 9, 2, 8, 3, 7]) == [1, 9, 2, 8, 3, 7]


def test_c15_r1():
    # [R1/normal] Índices pares em ordem inversa com 4 elementos
    assert sort_even([10, 1, 8, 2]) == [8, 1, 10, 2]


def test_c16_r1():
    # [R1/normal] Valores ímpares/pares variados: apenas os índices pares são reordenados
    assert sort_even([11, 22, 33, 44, 55, 66, 77]) == [11, 22, 33, 44, 55, 66, 77]


def test_c17_r1():
    # [R1/normal] Floats nos índices pares são ordenados e os ímpares preservados
    assert sort_even([2.5, 1.0, 0.5, 3.0]) == [0.5, 1.0, 2.5, 3.0]


def test_c18_r1():
    # [R1/normal] Lista com strings: índices pares ordenados lexicograficamente, ímpares preservados
    assert sort_even(['c', 'x', 'a', 'y', 'b']) == ['a', 'x', 'b', 'y', 'c']


def test_c19_r1():
    # [R1/normal] Lista de 2 elementos já em ordem decrescente: apenas índice par 0 existe, nada muda
    assert sort_even([10, 3]) == [10, 3]


def test_c20_r1():
    # [R1/normal] Lista grande com índices pares desordenados: os elementos pares são ordenados e os ímpares permanecem
    assert sort_even([9, 0, 7, 1, 5, 2, 3, 3, 1, 4]) == [1, 0, 3, 1, 5, 2, 7, 3, 9, 4]


def test_c21_r1():
    # [R1/fronteira] Lista com números muito grandes nos índices pares são ordenados corretamente
    assert sort_even([10**30, 1, 5, 2]) == [5, 1, 10**30, 2]


def test_c22_r1():
    # [R1/invalida] Elementos incomparáveis nos índices pares (int e str) devem levantar TypeError ao ordenar
    with pytest.raises(TypeError):
        sort_even([1, 2, 'a', 3])
