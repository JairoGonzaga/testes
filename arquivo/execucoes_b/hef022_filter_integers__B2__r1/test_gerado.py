"""Testes gerados pela condição B2 (agente v2) para hef022_filter_integers."""

import math

import pytest

from alvo import filter_integers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ignora string e float, mantém apenas o inteiro 5
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: mantém inteiros e descarta string, dict e lista vazios
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert filter_integers([]) == []


def test_c4_r1():
    # [R1/normal] Lista só com inteiros devolve todos, na mesma ordem
    assert filter_integers([5, 3, 9, 1]) == [5, 3, 9, 1]


def test_c5_r1():
    # [R1/normal] Lista sem nenhum inteiro devolve lista vazia
    assert filter_integers(['a', 'b', 1.5, None]) == []


def test_c6_r1():
    # [R1/normal] Preserva a ordem original dos inteiros entre valores não inteiros
    assert filter_integers(['x', 7, 'y', 2, 8.0, 4]) == [7, 2, 4]


def test_c7_r1():
    # [R1/normal] Inteiros negativos são inteiros e devem ser mantidos
    assert filter_integers([-1, -20, 3]) == [-1, -20, 3]


def test_c8_r1():
    # [R1/normal] Zero é inteiro e deve ser mantido
    assert filter_integers([0, '0', 0.0, 1]) == [0, 1]


def test_c9_r1():
    # [R1/normal] Lista apenas com inteiros positivos pequenos devolve todos os valores
    assert filter_integers([1, 2, 3]) == [1, 2, 3]


def test_c10_r1():
    # [R1/normal] Floats com valor inteiro (ex.: 2.0) não são inteiros e devem ser descartados
    assert filter_integers([2.0, 3, 4.0]) == [3]


def test_c11_r1():
    # [R1/normal] Strings numéricas não são inteiros e devem ser descartadas
    assert filter_integers(['1', '42', 42]) == [42]


def test_c12_r1():
    # [R1/normal] Listas aninhadas não são inteiros e devem ser descartadas, mas o inteiro isolado é mantido
    assert filter_integers([[1, 2], 3, [4]]) == [3]


def test_c13_r1():
    # [R1/normal] Dicionários e conjuntos não são inteiros e devem ser descartados
    assert filter_integers([{'k': 1}, 5, {1, 2}]) == [5]


def test_c14_r1():
    # [R1/normal] None não é inteiro e deve ser descartado
    assert filter_integers([None, 10, None]) == [10]


def test_c15_r1():
    # [R1/normal] Inteiros grandes (além de 64 bits) são inteiros e devem ser mantidos
    assert filter_integers([10**30, 'x', -10**20]) == [10**30, -10**20]


def test_c16_r1():
    # [R1/normal] Float infinito não é inteiro e deve ser descartado
    assert filter_integers([float('inf'), 6]) == [6]


def test_c17_r1():
    # [R1/normal] Bytes não são inteiros e devem ser descartados
    assert filter_integers([b'12', 12]) == [12]


def test_c18_r1():
    # [R1/normal] Tupla não é inteiro e deve ser descartada
    assert filter_integers([(1, 2), 3]) == [3]


def test_c19_r1():
    # [R1/normal] Lista com inteiros repetidos mantém todas as ocorrências inteiras e descarta as não inteiras
    assert filter_integers([2, 2, '2', 2, 2.0]) == [2, 2, 2]


def test_c20_r1():
    # [R1/normal] Lista mista com valores de vários tipos devolve somente os inteiros, em ordem
    assert filter_integers([None, 'a', 1, 2.5, [3], 4, {'5': 5}, -6]) == [1, 4, -6]


def test_c21_r1():
    # [R1/fronteira] Entrada cujo único elemento é o inteiro zero retorna lista com esse único inteiro
    assert filter_integers([0]) == [0]


def test_c22_r1():
    # [R1/fronteira] Entrada cujo único elemento é um float zero retorna lista vazia
    assert filter_integers([0.0]) == []
