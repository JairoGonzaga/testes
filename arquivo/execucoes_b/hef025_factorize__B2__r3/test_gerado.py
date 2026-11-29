"""Testes gerados pela condição B2 (agente v2) para hef025_factorize."""

import math

import pytest

from alvo import factorize


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2*2*2, fatores repetidos conforme multiplicidade
    assert factorize(8) == [2, 2, 2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 25 = 5*5
    assert factorize(25) == [5, 5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 70 = 2*5*7, ordem crescente
    assert factorize(70) == [2, 5, 7]


def test_c4_r1():
    # [R1/normal] Número primo retorna ele mesmo como único fator
    assert factorize(13) == [13]


def test_c5_r1():
    # [R1/normal] Potência de 2 com multiplicidade alta
    assert factorize(1024) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]


def test_c6_r1():
    # [R1/normal] Fatores primos distintos, ordem crescente, sem repetição
    assert factorize(30) == [2, 3, 5]


def test_c7_r1():
    # [R1/normal] Fator 2 repetido seguido de fator maior: 12 = 2*2*3
    assert factorize(12) == [2, 2, 3]


def test_c8_r1():
    # [R1/normal] Cubo de primo: 27 = 3*3*3
    assert factorize(27) == [3, 3, 3]


def test_c9_r1():
    # [R1/normal] Multiplicidades mistas: 360 = 2^3 * 3^2 * 5
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_c10_r1():
    # [R1/normal] Número composto de dois primos grandes: 91 = 7*13
    assert factorize(91) == [7, 13]


def test_c11_r1():
    # [R1/normal] Produto dos fatores deve ser igual à entrada (verificado com 2310 = 2*3*5*7*11)
    assert factorize(2310) == [2, 3, 5, 7, 11]


def test_c12_r1():
    # [R1/normal] Número 2 é primo e retorna [2]
    assert factorize(2) == [2]


def test_c13_r1():
    # [R1/fronteira] Menor primo ímpar: 3 retorna [3]
    assert factorize(3) == [3]


def test_c14_r1():
    # [R1/fronteira] Menor composto: 4 = 2*2
    assert factorize(4) == [2, 2]


def test_c15_r1():
    # [R1/fronteira] Lado abaixo do primo 2: 1 não tem fatores primos, lista vazia
    assert factorize(1) == []


def test_c16_r1():
    # [R1/normal] Primo grande: 7919 é primo e retorna ele mesmo
    assert factorize(7919) == [7919]


def test_c17_r1():
    # [R1/normal] Número grande com fatores repetidos: 10**6 = 2^6 * 5^6
    assert factorize(1000000) == [2, 2, 2, 2, 2, 2, 5, 5, 5, 5, 5, 5]


def test_c18_r1():
    # [R1/normal] Produto dos fatores retornados é igual à entrada (48 = 2*2*2*2*3)
    assert factorize(48) == [2, 2, 2, 2, 3]


def test_c19_r1():
    # [R1/normal] Quadrado de primo: 49 = 7*7
    assert factorize(49) == [7, 7]


def test_c20_r1():
    # [R1/normal] Número 9 = 3*3 com repetição de fator ímpar
    assert factorize(9) == [3, 3]


def test_c21_r1():
    # [R1/normal] Número grande composto: 2*3*5*7*11*13 = 30030, ordem crescente
    assert factorize(30030) == [2, 3, 5, 7, 11, 13]


def test_c22_r1():
    # [R1/normal] Ordem crescente com primos fora de ordem de aparição: 6 = 2*3
    assert factorize(6) == [2, 3]
