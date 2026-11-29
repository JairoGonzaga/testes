"""Testes gerados pela condição B2 (agente v2) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena por quantidade de bits 1 e, empate, pelo valor decimal
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com 0 incluído: 0 (zero uns) vem primeiro
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Ordenação primária por quantidade de uns: 7 (111) após 3 (11) e 5 (101), e 8 (1000) antes de 7
    assert sort_array([7, 3, 8, 5]) == [8, 3, 5, 7]


def test_c4_r1():
    # [R1/normal] Empate em popcount ordenado por valor decimal crescente: 3, 5, 6 têm dois uns
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_c5_r1():
    # [R1/normal] Potências de dois (um único bit 1) ordenadas pelo valor decimal
    assert sort_array([16, 1, 8, 2, 4]) == [1, 2, 4, 8, 16]


def test_c6_r1():
    # [R1/normal] Números com popcount igual a 1 em ordem decimal, misturados com zero
    assert sort_array([32, 0, 4, 1]) == [0, 1, 4, 32]


def test_c7_r1():
    # [R1/normal] Lista com valores repetidos: duplicatas ficam adjacentes e ordenadas
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_c8_r1():
    # [R1/normal] Lista de um único elemento permanece igual
    assert sort_array([9]) == [9]


def test_c9_r1():
    # [R1/normal] Lista já ordenada pelo critério não deve ser alterada
    assert sort_array([0, 1, 2, 4, 8]) == [0, 1, 2, 4, 8]


def test_c10_r1():
    # [R1/normal] Ordem decrescente de valor com mesma popcount deve ser invertida para crescente
    assert sort_array([15, 7, 11, 13, 14]) == [7, 11, 13, 14, 15]


def test_c11_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert sort_array([]) == []


def test_c12_r1():
    # [R1/fronteira] Valor 1 e valor 0 no limite inferior do domínio não negativo
    assert sort_array([1, 0]) == [0, 1]


def test_c13_r1():
    # [R1/normal] Grande valor com muitos uns (2^20 - 1) versus valor com poucos uns: o de menos uns vem primeiro
    assert sort_array([1048575, 1048576]) == [1048576, 1048575]


def test_c14_r1():
    # [R1/normal] Valores grandes com mesma popcount ordenados por valor decimal
    assert sort_array([1024, 2048, 4096, 512]) == [512, 1024, 2048, 4096]


def test_c15_r1():
    # [R1/normal] Mistura de popcounts diferentes em uma lista maior, verificando critério completo
    assert sort_array([10, 12, 9, 6, 1, 0, 15]) == [0, 1, 6, 9, 10, 12, 15]


def test_c16_r1():
    # [R1/normal] Retorno é uma lista (mesmo tipo de entrada)
    assert sort_array([2, 1]) == [1, 2]


def test_c17_r1():
    # [R1/normal] Todos os elementos iguais permanecem na mesma ordem de valor
    assert sort_array([5, 5, 5]) == [5, 5, 5]


def test_c18_r1():
    # [R1/normal] Números com popcount 2 em ordem crescente de valor, sem misturar popcounts
    assert sort_array([10, 3, 12, 5, 6, 9]) == [3, 5, 6, 9, 10, 12]


def test_c19_r1():
    # [R1/normal] Lista com apenas zero e potências de dois de popcount 1 em ordem decimal
    assert sort_array([2, 0, 1]) == [0, 1, 2]


def test_c20_r1():
    # [R1/normal] Valores muito grandes com popcount igual ordenados por valor decimal
    assert sort_array([2**40 + 2**3, 2**40 + 2**1]) == [2**40 + 2**1, 2**40 + 2**3]
