"""Testes gerados pela condição B (agente) para hef022_filter_integers."""

import math

import pytest

from alvo import filter_integers


def test_c1_r1():
    # [R1/normal] Lista mista: descarta string e float, mantém apenas o inteiro (exemplo da docstring)
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_c2_r1():
    # [R1/normal] Lista com inteiros e não inteiros (string, dict, list); mantém somente os inteiros na ordem original (exemplo da docstring)
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista contendo apenas inteiros: todos são mantidos
    assert filter_integers([1, 2, 3]) == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] Lista sem nenhum inteiro: retorna lista vazia
    assert filter_integers(['a', 3.14, {}, []]) == []


def test_c5_r1():
    # [R1/fronteira] Lista vazia de entrada: retorna lista vazia
    assert filter_integers([]) == []


def test_c6_r1():
    # [R1/fronteira] Inteiros negativos e zero são inteiros e devem ser mantidos
    assert filter_integers([-1, 0, 7, -10]) == [-1, 0, 7, -10]


def test_c7_r1():
    # [R1/fronteira] Booleanos (subclasses de int em Python) não devem ser tratados como inteiros; apenas o inteiro 1 é mantido...
    assert filter_integers([True, False, 2]) == [2]


def test_c8_r1():
    # [R1/fronteira] Floats com valor inteiro (ex.: 4.0) não são inteiros e devem ser descartados
    assert filter_integers([4.0, 4, 5.5]) == [4]


def test_c9_r1():
    # [R1/fronteira] Inteiros grandes (além de 64 bits) são inteiros e devem ser mantidos
    assert filter_integers([10**30, 'x']) == [10**30]
