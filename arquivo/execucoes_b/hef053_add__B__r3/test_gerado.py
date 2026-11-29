"""Testes gerados pela condição B (agente) para hef053_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Soma de dois inteiros positivos conforme exemplo da docstring (2 + 3 = 5)
    assert add(2, 3) == 5


def test_c2_r1():
    # [R1/normal] Soma de dois inteiros positivos conforme exemplo da docstring (5 + 7 = 12)
    assert add(5, 7) == 12


def test_c3_r1():
    # [R1/fronteira] Soma com zero como elemento neutro (0 + 0 = 0)
    assert add(0, 0) == 0


def test_c4_r1():
    # [R1/fronteira] Soma com zero à direita não altera o valor (7 + 0 = 7)
    assert add(7, 0) == 7


def test_c5_r1():
    # [R1/fronteira] Soma com zero à esquerda não altera o valor (0 + 7 = 7)
    assert add(0, 7) == 7


def test_c6_r1():
    # [R1/normal] Soma de inteiros negativos (-2 + -3 = -5)
    assert add(-2, -3) == -5


def test_c7_r1():
    # [R1/normal] Soma de inteiro positivo e negativo com resultado negativo (2 + -5 = -3)
    assert add(2, -5) == -3


def test_c8_r1():
    # [R1/normal] Soma de inteiro negativo e positivo com resultado positivo (-2 + 5 = 3)
    assert add(-2, 5) == 3


def test_c9_r1():
    # [R1/normal] Soma que resulta em zero entre opostos (-4 + 4 = 0)
    assert add(-4, 4) == 0


def test_c10_r1():
    # [R1/normal] Passagem de argumentos por nome (keyword) conforme assinatura (x=2, y=3)
    assert add(x=2, y=3) == 5


def test_c11_r1():
    # [R1/fronteira] Soma de inteiros grandes além de 64 bits, sem overflow (10**30 + 10**30)
    assert add(10**30, 10**30) == 2*10**30
