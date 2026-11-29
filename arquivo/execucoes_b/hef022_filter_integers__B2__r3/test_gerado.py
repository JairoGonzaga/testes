"""Testes gerados pela condição B2 (agente v2) para hef022_filter_integers."""

import math

import pytest

from alvo import filter_integers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: strings e float são descartados, apenas o inteiro 5 permanece
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: inteiros são mantidos, str, dict e list são descartados
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert filter_integers([]) == []


def test_c4_r1():
    # [R1/normal] Lista somente com inteiros é devolvida inteira e na mesma ordem
    assert filter_integers([10, -3, 0, 7]) == [10, -3, 0, 7]


def test_c5_r1():
    # [R1/normal] Lista sem nenhum inteiro devolve lista vazia
    assert filter_integers(['x', 'y', None, 1.5]) == []


def test_c6_r1():
    # [R1/normal] Ordem original dos inteiros é preservada em meio a outros tipos
    assert filter_integers([9, 'a', 3, 'b', 1]) == [9, 3, 1]


def test_c7_r1():
    # [R1/normal] Inteiros repetidos são mantidos (sem deduplicação)
    assert filter_integers([2, 2, '2', 2]) == [2, 2, 2]


def test_c8_r1():
    # [R1/normal] Float com valor inteiro (2.0) não é inteiro e deve ser descartado
    assert filter_integers([2.0, 3, 4.0]) == [3]


def test_c9_r1():
    # [R1/fronteira] Zero é inteiro e deve ser mantido; a string '0' e o float 0.0 são descartados
    assert filter_integers([0, '0', 0.0]) == [0]


def test_c10_r1():
    # [R1/fronteira] Inteiros negativos são inteiros e devem ser mantidos; string '-1' é descartada
    assert filter_integers([-1, -100, '-1']) == [-1, -100]


def test_c11_r1():
    # [R1/fronteira] Inteiro muito grande (além de 64 bits) continua sendo inteiro
    assert filter_integers([10**30, 1]) == [10**30, 1]


def test_c12_r1():
    # [R1/fronteira] Infinito float não é inteiro e deve ser descartado
    assert filter_integers([float('inf'), 4]) == [4]


def test_c13_r1():
    # [R1/fronteira] NaN float não é inteiro e deve ser descartado
    assert filter_integers([float('nan'), 4]) == [4]


def test_c14_r1():
    # [R1/fronteira] Lista de um único inteiro devolve lista com esse inteiro
    assert filter_integers([42]) == [42]


def test_c15_r1():
    # [R1/normal] Tuplas, sets e dicts contendo inteiros não são inteiros e são descartados
    assert filter_integers([(1, 2), {3}, {4: 5}, 6]) == [6]


def test_c16_r1():
    # [R1/normal] None é descartado
    assert filter_integers([None, 8, None]) == [8]


def test_c17_r1():
    # [R1/normal] Strings numéricas não são inteiros e são descartadas
    assert filter_integers(['1', '22', 3]) == [3]


def test_c18_r1():
    # [R1/normal] Lista aninhada não é achatada: apenas o elemento inteiro de primeiro nível é considerado
    assert filter_integers([[1, 2], 5]) == [5]


def test_c19_r1():
    # [R1/normal] Tipos mistos com vários inteiros: apenas os inteiros são mantidos na ordem original
    assert filter_integers([0.5, 'a', -2, None, 7, [], 0]) == [-2, 7, 0]


def test_c20_r1():
    # [R1/normal] Lista com inteiros em posições intercaladas com outros tipos, incluindo inteiro no início e no fim
    assert filter_integers([5, 'x', 6.5, 'y', 7]) == [5, 7]
