"""Testes gerados pela condição B2 (agente v2) para hef058_common."""

import math

import pytest

from alvo import common


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: elementos comuns únicos e ordenados
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: lista menor contida na maior, resultado ordenado
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_c3_r1():
    # [R1/normal] Ordem de entrada invertida produz o mesmo resultado (simetria)
    assert common([3, 2], [5, 3, 2, 8]) == [2, 3]


def test_c4_r1():
    # [R1/normal] Listas sem nenhum elemento em comum resultam em lista vazia
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_c5_r1():
    # [R1/normal] Listas idênticas: retorna todos os elementos únicos ordenados
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_c6_r1():
    # [R1/normal] Elementos repetidos em uma das listas aparecem uma única vez no resultado
    assert common([2, 2, 2, 7], [2, 7, 7]) == [2, 7]


def test_c7_r1():
    # [R1/normal] Elementos repetidos em ambas as listas aparecem uma única vez
    assert common([4, 4, 9, 9], [9, 9, 4, 4]) == [4, 9]


def test_c8_r1():
    # [R1/normal] Resultado está em ordem crescente mesmo quando as entradas não estão ordenadas
    assert common([9, 1, 5, 3], [5, 9, 1]) == [1, 5, 9]


def test_c9_r1():
    # [R1/normal] Números negativos são tratados como elementos comuns normais
    assert common([-3, -1, 0, 2], [0, -3, 5]) == [-3, 0]


def test_c10_r1():
    # [R1/normal] Strings comuns são retornadas ordenadas lexicograficamente e sem duplicatas
    assert common(['pear', 'apple', 'fig', 'apple'], ['fig', 'kiwi', 'apple']) == ['apple', 'fig']


def test_c11_r1():
    # [R1/normal] Um único elemento comum entre listas maiores
    assert common([10, 20, 30], [40, 20, 60]) == [20]


def test_c12_r1():
    # [R1/normal] Todos os elementos de uma lista pertencem à outra, com repetições em ambas
    assert common([1, 1, 2, 3, 3], [3, 2, 1, 4]) == [1, 2, 3]


def test_c13_r1():
    # [R1/fronteira] Lista vazia como primeiro argumento resulta em lista vazia
    assert common([], [1, 2, 3]) == []


def test_c14_r1():
    # [R1/fronteira] Lista vazia como segundo argumento resulta em lista vazia
    assert common([1, 2, 3], []) == []


def test_c15_r1():
    # [R1/fronteira] Ambas as listas vazias resultam em lista vazia
    assert common([], []) == []


def test_c16_r1():
    # [R1/fronteira] Listas com um único elemento iguais retornam esse elemento
    assert common([7], [7]) == [7]


def test_c17_r1():
    # [R1/fronteira] Listas com um único elemento diferentes retornam lista vazia
    assert common([7], [8]) == []


def test_c18_r1():
    # [R1/fronteira] Zero como elemento comum é incluído no resultado
    assert common([0, 1], [0]) == [0]


def test_c19_r1():
    # [R1/fronteira] Valores muito grandes como elementos comuns são preservados e ordenados
    assert common([10**30, 5], [10**30, 1]) == [10**30]


def test_c20_r1():
    # [R1/invalida] Elementos não comparáveis entre si (mistura de tipos) impedem a ordenação e geram erro de tipo
    with pytest.raises(TypeError):
        common([1, 'a'], [1, 'a'])
