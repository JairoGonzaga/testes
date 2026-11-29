"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef094_skjkasdkd."""

import math

import pytest

from alvo import skjkasdkd


def test_c1_r1():
    # [R1/normal] Exemplo 5 da docstring: maior primo 4597 (não é primo? 4597 é primo) soma dos dígitos 25
    r = skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c2_r1():
    # [R1/normal] Exemplo 1 da docstring: maior primo 181, soma dos dígitos 10
    r = skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: maior primo 5107 (primo) ou 83278 não primo; resultado 13
    r = skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3])
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c4_r1():
    # [R1/normal] Exemplo 4 da docstring: maior primo 91? não, 83 é o maior primo; soma 11
    r = skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6])
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c5_r1():
    # [R1/normal] Exemplo 5 da docstring: maior primo 3, soma 3
    r = skjkasdkd([0, 81, 12, 3, 1, 21])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Exemplo 6 da docstring: maior primo 7, soma 7
    r = skjkasdkd([0, 8, 1, 2, 1, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c7_r1():
    # [R1/fronteira] Lista com um único primo
    r = skjkasdkd([2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/fronteira] Lista com um único elemento não primo (1)
    r = skjkasdkd([1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] Menor primo possível 2, soma dos dígitos 2
    r = skjkasdkd([0, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/fronteira] Primo de um dígito 3 é o maior primo, soma 3
    r = skjkasdkd([3, 4, 6, 8, 9])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c11_r1():
    # [R1/fronteira] Primos repetidos: maior primo 5, soma 5
    r = skjkasdkd([5, 5, 5, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c12_r1():
    # [R1/fronteira] Maior primo com dois dígitos 11, soma 2
    r = skjkasdkd([11, 4, 9])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/fronteira] Primo 10 não é primo; maior primo 7 entre 10,7,4
    r = skjkasdkd([10, 7, 4])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c14_r1():
    # [R1/fronteira] Maior primo 97 soma 16
    r = skjkasdkd([97, 89, 4])
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c15_r1():
    # [R1/fronteira] Lista somente com zeros e unidades, sem primos
    r = skjkasdkd([0, 0, 1, 1, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Primo 13 com ordem invertida, soma 4
    r = skjkasdkd([13, 2, 7])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c17_r1():
    # [R1/normal] Primo de três dígitos 101, soma 2
    r = skjkasdkd([101, 100, 4])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/normal] Lista de tamanho um com primo 37 soma 10
    r = skjkasdkd([37])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c19_r1():
    # [R1/normal] Primos e compostos mistos, maior primo 29 soma 11
    r = skjkasdkd([15, 29, 21, 25, 4])
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c20_r1():
    # [R1/invalida] Lista vazia: regras não definem resultado; não incluído como expectativa
    r = skjkasdkd([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/normal] Primo 19 com outros primos menores, soma 10
    r = skjkasdkd([2, 3, 5, 7, 11, 13, 17, 19])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c22_r1():
    # [R1/normal] Primo 61 entre números grandes não primos, soma 7
    r = skjkasdkd([100, 200, 61, 300])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c23_r1():
    # [R1/fronteira] Maior primo 1009 soma 10
    r = skjkasdkd([1009, 1000, 999])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c24_r1():
    # [R1/normal] Primo 23 com 0 e 1 presentes, soma 5
    r = skjkasdkd([0, 1, 23, 9])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c25_r1():
    # [R1/normal] Primo 71 e 73, maior 73, soma 10
    r = skjkasdkd([71, 73, 75])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c26_r1():
    # [R1/fronteira] Lista com apenas o primo 2 e zero, soma 2
    r = skjkasdkd([0, 2])
    assert type(r).__name__ == 'int'
    assert r == 2
