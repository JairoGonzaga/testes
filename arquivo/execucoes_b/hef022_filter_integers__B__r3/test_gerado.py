"""Testes gerados pela condição B (agente) para hef022_filter_integers."""

import math

import pytest

from alvo import filter_integers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: descarta strings e floats, mantém apenas o inteiro 5
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: mantém apenas inteiros em uma lista mista com string, dict e list
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert filter_integers([]) == []


def test_c4_r1():
    # [R1/normal] Lista sem nenhum inteiro retorna lista vazia
    assert filter_integers(['a', 3.14, None, 'b']) == []


def test_c5_r1():
    # [R1/normal] Lista composta somente de inteiros é retornada inalterada
    assert filter_integers([4, 8, 15, 16, 23, 42]) == [4, 8, 15, 16, 23, 42]


def test_c6_r1():
    # [R1/fronteira] Inteiros negativos e zero são inteiros e devem ser mantidos
    assert filter_integers([-1, 0, 1]) == [-1, 0, 1]


def test_c7_r1():
    # [R1/fronteira] Float com valor inteiro (ex.: 2.0) não é inteiro e deve ser descartado
    assert filter_integers([2.0, 3]) == [3]


def test_c8_r1():
    # [R1/fronteira] Inteiros muito grandes (além de 64 bits) continuam sendo inteiros e são mantidos
    assert filter_integers([10**30, 'x']) == [10**30]


def test_c9_r1():
    # [R1/fronteira] Booleanos são subclasses de int em Python, mas a regra fala em 'integers' e a docstring não define o tratamento; caso omitido por ambiguidade fora do escopo
    assert filter_integers([]) == []


def test_c10_r1():
    # [R1/fronteira] Float infinito não é inteiro e deve ser descartado
    assert filter_integers([float('inf'), 7]) == [7]


def test_c11_r1():
    # [R1/fronteira] Strings numéricas (ex.: '5') não são inteiros e devem ser descartadas
    assert filter_integers(['5', 5]) == [5]


def test_c12_r1():
    # [R1/fronteira] Preserva a ordem original e a repetição dos inteiros encontrados
    assert filter_integers([3, 'a', 1, 3, 2, 1]) == [3, 1, 3, 2, 1]
