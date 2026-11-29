"""Testes gerados pela condição B2 (agente v2) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de tamanho ímpar, pares ordenados nas posições pares
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: índices pares [5,3] ordenados para [3,5]; índices ímpares mantidos (6,4)
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/normal] Índices pares em ordem decrescente devem ser ordenados crescentemente; ímpares intactos
    assert sort_even([9, 2, 7, 4, 5, 6]) == [5, 2, 7, 4, 9, 6]


def test_c4_r1():
    # [R1/normal] Índices pares já ordenados: a lista não deve mudar
    assert sort_even([1, 9, 2, 8, 3, 7]) == [1, 9, 2, 8, 3, 7]


def test_c5_r1():
    # [R1/normal] Valores ímpares (posições ímpares) permanecem nas mesmas posições mesmo quando são menores que os pares
    assert sort_even([4, 1, 3, 0, 2, 9]) == [2, 1, 3, 0, 4, 9]


def test_c6_r1():
    # [R1/normal] Valores repetidos nas posições pares são ordenados mantendo a multiplicidade
    assert sort_even([3, 0, 1, 0, 2, 0]) == [1, 0, 2, 0, 3, 0]


def test_c7_r1():
    # [R1/normal] Números negativos nas posições pares são ordenados corretamente
    assert sort_even([0, 5, -3, -1, -7, 2]) == [-7, 5, -3, -1, 0, 2]


def test_c8_r1():
    # [R1/normal] Números decimais nas posições pares são ordenados corretamente
    assert sort_even([2.5, 1.0, 0.5, 4.0]) == [0.5, 1.0, 2.5, 4.0]


def test_c9_r1():
    # [R1/normal] Strings nas posições pares são ordenadas lexicograficamente; posições ímpares intactas
    assert sort_even(['c', 'x', 'a', 'y', 'b']) == ['a', 'x', 'b', 'y', 'c']


def test_c10_r1():
    # [R1/normal] Lista de ímpares, mais elementos nas posições pares: o último índice par também é ordenado
    assert sort_even([8, 1, 6, 2, 4]) == [4, 1, 6, 2, 8]


def test_c11_r1():
    # [R1/normal] Os valores ímpares são preservados exatamente, sem reordenação entre si
    assert sort_even([7, 9, 1, 5, 3, 2, 8, 0]) == [1, 9, 3, 5, 7, 2, 8, 0]


def test_c12_r1():
    # [R1/fronteira] Lista de comprimento 2: apenas o índice par 0 é ordenado trivialmente, lista inalterada
    assert sort_even([2, 1]) == [2, 1]


def test_c13_r1():
    # [R1/fronteira] Lista de comprimento 1: único elemento permanece igual
    assert sort_even([42]) == [42]


def test_c14_r1():
    # [R1/fronteira] Lista vazia: retorno deve ser lista vazia
    assert sort_even([]) == []


def test_c15_r1():
    # [R1/fronteira] Lista de comprimento 3 com pares fora de ordem nos extremos: índices 0 e 2 trocados, índice 1 intacto
    assert sort_even([3, 1, 1]) == [1, 1, 3]


def test_c16_r1():
    # [R1/fronteira] Lista com todos os elementos iguais: retorno idêntico à entrada
    assert sort_even([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_c17_r1():
    # [R1/normal] Lista de 6 elementos com índices pares invertidos: apenas pares são reordenados
    assert sort_even([6, 5, 4, 3, 2, 1]) == [2, 5, 4, 3, 6, 1]


def test_c18_r1():
    # [R1/normal] Lista ímpar de tamanho 7 com valores pares desordenados
    assert sort_even([10, 0, 4, 0, 1, 0, 7]) == [1, 0, 4, 0, 7, 0, 10]


def test_c19_r1():
    # [R1/normal] Valores grandes (inteiros muito grandes) nas posições pares são ordenados corretamente
    assert sort_even([10**30, 1, 5, 2]) == [5, 1, 10**30, 2]


def test_c20_r1():
    # [R1/normal] Floats com infinito nas posições pares são ordenados (-inf antes de inf)
    assert sort_even([float('inf'), 0, float('-inf'), 1]) == [float('-inf'), 0, float('inf'), 1]


def test_c21_r1():
    # [R1/normal] Elementos nas posições pares de tipos mistos comparáveis (int e float) são ordenados por valor
    assert sort_even([3, 0, 1.5, 0, 2]) == [1.5, 0, 2, 0, 3]
