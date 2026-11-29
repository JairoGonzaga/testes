"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef094_skjkasdkd."""

import math

import pytest

from alvo import skjkasdkd


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: maior primo é 181, soma dos dígitos 10
    r = skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: maior primo é 4597, soma dos dígitos 25
    r = skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: maior primo é 5107, soma dos dígitos 13
    r = skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3])
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c4_r1():
    # [R1/normal] Exemplo 4 da docstring: maior primo é 99? não; primo 83 com soma 11
    r = skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6])
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c5_r1():
    # [R1/normal] Exemplo 5 da docstring: maior primo é 3, soma 3
    r = skjkasdkd([0, 81, 12, 3, 1, 21])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Exemplo 6 da docstring: maior primo é 7, soma 7
    r = skjkasdkd([0, 8, 1, 2, 1, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento primo
    r = skjkasdkd([2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/fronteira] Lista com um único elemento primo de dois dígitos
    r = skjkasdkd([11])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c9_r1():
    # [R1/fronteira] Primo de um dígito como maior primo (soma = o próprio valor)
    r = skjkasdkd([5, 4, 6, 1, 0])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c10_r1():
    # [R1/fronteira] Menor primo (2) é o único primo presente, entre não primos
    r = skjkasdkd([4, 6, 8, 9, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/fronteira] Maior primo aparece repetido na lista
    r = skjkasdkd([7, 7, 7, 3])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c12_r1():
    # [R1/fronteira] Primo com dígitos somando algo maior que um dígito (13 -> 4)
    r = skjkasdkd([13, 9, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c13_r1():
    # [R1/fronteira] Primo grande com zero no meio (101 -> 2)
    r = skjkasdkd([101, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] Compara primos de dígitos diferentes; o maior é 97 (soma 16)
    r = skjkasdkd([2, 3, 5, 7, 11, 97, 89])
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c15_r1():
    # [R1/fronteira] Lista só com 0 e 1, que não são primos
    r = skjkasdkd([0, 1, 0, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Lista só com não primos (sem primo), limite de ausência
    r = skjkasdkd([4, 6, 8, 9, 10, 12])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Lista vazia, ausência total de elementos
    r = skjkasdkd([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] Lista com negativos e primos: negativos não são primos
    r = skjkasdkd([-7, -3, 5, 2])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c19_r1():
    # [R1/fronteira] Primo maior precedido de primo menor na lista (ordem invertida)
    r = skjkasdkd([17, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 8
