"""Testes gerados pela condição B (agente) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de 3 elementos; índices pares (0 e 2) são ordenados entre si, índice ímpar (1) permanece igual
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores nos índices pares (5, 3) são ordenados para (3, 5); índices ímpares (6, 4) são mantidos nas mesmas posições
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/fronteira] Lista vazia: não há índices pares nem ímpares; o retorno deve ser uma lista vazia
    assert sort_even([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0, par): permanece igual
    assert sort_even([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas o índice par 0 é 'ordenado' (um único valor), o índice ímpar 1 permanece igual
    assert sort_even([9, 4]) == [9, 4]


def test_c6_r1():
    # [R1/normal] Valores nos índices pares já em ordem crescente: o resultado deve ser idêntico à entrada
    assert sort_even([1, 8, 2, 7, 3]) == [1, 8, 2, 7, 3]


def test_c7_r1():
    # [R1/normal] Valores nos índices pares em ordem decrescente: devem ser ordenados em ordem crescente, mantendo os ímpares nas posições originais
    assert sort_even([4, 1, 3, 2, 2, 5]) == [2, 1, 2, 2, 4, 5]


def test_c8_r1():
    # [R1/normal] Valores repetidos nos índices pares: a ordenação deve preservar as repetições e os ímpares devem permanecer iguais
    assert sort_even([3, 9, 1, 9, 3, 9]) == [1, 9, 3, 9, 3, 9]


def test_c9_r1():
    # [R1/normal] Valores negativos e zero nos índices pares são ordenados normalmente; ímpares permanecem iguais
    assert sort_even([0, -1, -5, 2, 3, 0]) == [-5, -1, 0, 2, 0, 0]


def test_c10_r1():
    # [R1/normal] Lista sem nenhum índice ímpar relevante alterado: verifica que o retorno é uma nova lista e que a entrada não é exigida como mutada, comparando apenas o valor retornado
    assert sort_even([10, 20, 30]) == [10, 20, 30]
