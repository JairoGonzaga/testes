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
    # [R1/normal] Potência de primo: 2^5 = 32 gera cinco fatores 2
    assert factorize(32) == [2, 2, 2, 2, 2]


def test_c6_r1():
    # [R1/normal] Potência de primo ímpar: 3^4 = 81
    assert factorize(81) == [3, 3, 3, 3]


def test_c7_r1():
    # [R1/normal] Ordem crescente com primos fora de ordem na fatoração natural: 60 = 2*2*3*5
    assert factorize(60) == [2, 2, 3, 5]


def test_c8_r1():
    # [R1/normal] Fatores repetidos de primos diferentes: 1 de 2 e de 3 em 12 = 2*2*3
    assert factorize(12) == [2, 2, 3]


def test_c9_r1():
    # [R1/normal] Produto dos fatores igual à entrada: 360 = 2*2*2*3*3*5
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_c10_r1():
    # [R1/normal] Número grande com dois primos: 1001 = 7*11*13
    assert factorize(1001) == [7, 11, 13]


def test_c11_r1():
    # [R1/normal] Produto de dois primos grandes iguais: 49 = 7*7
    assert factorize(49) == [7, 7]


def test_c12_r1():
    # [R1/normal] Número 2 é primo e retorna [2]
    assert factorize(2) == [2]


def test_c13_r1():
    # [R1/fronteira] Menor primo ímpar 3 retorna [3]
    assert factorize(3) == [3]


def test_c14_r1():
    # [R1/fronteira] Produto de dois primos consecutivos pequenos: 6 = 2*3
    assert factorize(6) == [2, 3]


def test_c15_r1():
    # [R1/normal] Número com muitos fatores iguais: 1024 = 2^10
    assert factorize(1024) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]


def test_c16_r1():
    # [R1/normal] Número grande composto: 2*3*5*7*11 = 2310
    assert factorize(2310) == [2, 3, 5, 7, 11]


def test_c17_r1():
    # [R1/normal] Primo grande 97 retorna ele mesmo
    assert factorize(97) == [97]


def test_c18_r1():
    # [R1/normal] Multiplicidade mista: 2^3 * 3^2 = 72
    assert factorize(72) == [2, 2, 2, 3, 3]


def test_c19_r1():
    # [R1/normal] Número grande com fatores repetidos: 3^3 * 5^2 = 675
    assert factorize(675) == [3, 3, 3, 5, 5]


def test_c20_r1():
    # [R1/normal] Potência grande de primo: 7^4 = 2401
    assert factorize(2401) == [7, 7, 7, 7]


def test_c21_r1():
    # [R1/normal] Produto de primos distintos em ordem crescente: 2*3*5*7 = 210
    assert factorize(210) == [2, 3, 5, 7]
