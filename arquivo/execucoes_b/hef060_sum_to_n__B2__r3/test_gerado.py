"""Testes gerados pela condição B2 (agente v2) para hef060_sum_to_n."""

import math

import pytest

from alvo import sum_to_n


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma de 1 a 30 resulta em 465
    assert sum_to_n(30) == 465


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma de 1 a 100 resulta em 5050
    assert sum_to_n(100) == 5050


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: soma de 1 a 5 resulta em 15
    assert sum_to_n(5) == 15


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: soma de 1 a 10 resulta em 55
    assert sum_to_n(10) == 55


def test_c5_r1():
    # [R1/fronteira] Menor valor exemplificado: n=1 resulta em 1
    assert sum_to_n(1) == 1


def test_c6_r1():
    # [R1/normal] n=2 soma 1+2 = 3
    assert sum_to_n(2) == 3


def test_c7_r1():
    # [R1/normal] n=3 soma 1+2+3 = 6
    assert sum_to_n(3) == 6


def test_c8_r1():
    # [R1/normal] n=4 soma 1+2+3+4 = 10
    assert sum_to_n(4) == 10


def test_c9_r1():
    # [R1/normal] n=6 soma 1 a 6 = 21
    assert sum_to_n(6) == 21


def test_c10_r1():
    # [R1/normal] n=7 soma 1 a 7 = 28
    assert sum_to_n(7) == 28


def test_c11_r1():
    # [R1/normal] n=20 soma 1 a 20 = 210
    assert sum_to_n(20) == 210


def test_c12_r1():
    # [R1/normal] n=50 soma 1 a 50 = 1275
    assert sum_to_n(50) == 1275


def test_c13_r1():
    # [R1/normal] n=99 soma 1 a 99 = 4950
    assert sum_to_n(99) == 4950


def test_c14_r1():
    # [R1/fronteira] n=101, logo acima do exemplo de 100, soma = 5151
    assert sum_to_n(101) == 5151


def test_c15_r1():
    # [R1/normal] n=1000 soma 1 a 1000 = 500500
    assert sum_to_n(1000) == 500500


def test_c16_r1():
    # [R1/normal] n=10000 soma 1 a 10000 = 50005000
    assert sum_to_n(10000) == 50005000


def test_c17_r1():
    # [R1/normal] n grande: 10**6 soma 1 a 1000000 = 500000500000
    assert sum_to_n(10**6) == 500000500000


def test_c18_r1():
    # [R1/normal] n=12 soma 1 a 12 = 78
    assert sum_to_n(12) == 78


def test_c19_r1():
    # [R1/normal] n=15 soma 1 a 15 = 120
    assert sum_to_n(15) == 120


def test_c20_r1():
    # [R1/normal] n=25 soma 1 a 25 = 325
    assert sum_to_n(25) == 325


def test_c21_r1():
    # [R1/normal] n passado como argumento nomeado: n=10 resulta em 55
    assert sum_to_n(n=10) == 55
