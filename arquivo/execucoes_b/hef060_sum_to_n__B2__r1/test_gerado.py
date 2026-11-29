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
    # [R1/fronteira] Menor valor exemplificado: soma de 1 a 1 resulta em 1
    assert sum_to_n(1) == 1


def test_c6_r1():
    # [R1/normal] Soma de 1 a 2 resulta em 3
    assert sum_to_n(2) == 3


def test_c7_r1():
    # [R1/normal] Soma de 1 a 3 resulta em 6
    assert sum_to_n(3) == 6


def test_c8_r1():
    # [R1/normal] Soma de 1 a 4 resulta em 10
    assert sum_to_n(4) == 10


def test_c9_r1():
    # [R1/normal] Soma de 1 a 6 resulta em 21
    assert sum_to_n(6) == 21


def test_c10_r1():
    # [R1/normal] Soma de 1 a 7 resulta em 28
    assert sum_to_n(7) == 28


def test_c11_r1():
    # [R1/normal] Soma de 1 a 8 resulta em 36
    assert sum_to_n(8) == 36


def test_c12_r1():
    # [R1/normal] Soma de 1 a 9 resulta em 45
    assert sum_to_n(9) == 45


def test_c13_r1():
    # [R1/normal] Soma de 1 a 20 resulta em 210
    assert sum_to_n(20) == 210


def test_c14_r1():
    # [R1/normal] Soma de 1 a 50 resulta em 1275
    assert sum_to_n(50) == 1275


def test_c15_r1():
    # [R1/normal] Soma de 1 a 99 resulta em 4950 (valor logo abaixo do exemplo de 100)
    assert sum_to_n(99) == 4950


def test_c16_r1():
    # [R1/normal] Soma de 1 a 101 resulta em 5151 (valor logo acima do exemplo de 100)
    assert sum_to_n(101) == 5151


def test_c17_r1():
    # [R1/normal] Soma de 1 a 1000 resulta em 500500
    assert sum_to_n(1000) == 500500


def test_c18_r1():
    # [R1/normal] Soma de 1 a 10000 resulta em 50005000
    assert sum_to_n(10000) == 50005000


def test_c19_r1():
    # [R1/normal] Entrada passada como argumento nomeado n=30 resulta em 465
    assert sum_to_n(n=30) == 465


def test_c20_r1():
    # [R1/normal] Soma de 1 a 15 resulta em 120
    assert sum_to_n(15) == 120
