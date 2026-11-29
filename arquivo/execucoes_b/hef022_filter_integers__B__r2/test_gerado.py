"""Testes gerados pela condição B (agente) para hef022_filter_integers."""

import math

import pytest

from alvo import filter_integers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: strings e floats são descartados, apenas o inteiro 5 é mantido
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: apenas os inteiros 1, 2 e 3 são mantidos, descartando string, dict e lista
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista somente com inteiros é retornada inteira, na mesma ordem
    assert filter_integers([4, 1, 7]) == [4, 1, 7]


def test_c4_r1():
    # [R1/normal] Lista sem nenhum inteiro resulta em lista vazia
    assert filter_integers(['a', 2.5, None, [1]]) == []


def test_c5_r1():
    # [R1/fronteira] Lista vazia de entrada resulta em lista vazia
    assert filter_integers([]) == []


def test_c6_r1():
    # [R1/fronteira] Inteiros negativos e zero são inteiros e devem ser mantidos
    assert filter_integers([-1, 0, 1]) == [-1, 0, 1]


def test_c7_r1():
    # [R1/fronteira] Inteiros grandes (além do limite de 64 bits) são mantidos
    assert filter_integers([10**30, 2]) == [10**30, 2]


def test_c8_r1():
    # [R1/fronteira] Valores booleanos (subclasse de int em Python) não são inteiros para a regra e devem ser descartados
    assert filter_integers([True, False, 3]) == [3]


def test_c9_r1():
    # [R1/fronteira] Float com valor inteiro (2.0) não é inteiro e deve ser descartado
    assert filter_integers([2.0, 2]) == [2]


def test_c10_r1():
    # [R1/fronteira] Infinito e NaN (floats) são descartados
    assert filter_integers([float('inf'), float('nan'), 9]) == [9]


def test_c11_r1():
    # [R1/fronteira] Strings numéricas (ex.: '5') não são inteiros e devem ser descartadas
    assert filter_integers(['5', 5]) == [5]


def test_c12_r1():
    # [R1/fronteira] Inteiros repetidos são mantidos em todas as ocorrências
    assert filter_integers([3, 3, 'x', 3]) == [3, 3, 3]
