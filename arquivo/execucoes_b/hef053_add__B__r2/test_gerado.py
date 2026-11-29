"""Testes gerados pela condição B (agente) para hef053_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma de dois inteiros positivos (2 + 3)
    assert add(2, 3) == 5


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma de dois inteiros positivos (5 + 7)
    assert add(5, 7) == 12


def test_c3_r1():
    # [R1/normal] Soma com zero como elemento neutro (x + 0)
    assert add(7, 0) == 7


def test_c4_r1():
    # [R1/normal] Soma de dois zeros
    assert add(0, 0) == 0


def test_c5_r1():
    # [R1/normal] Soma de inteiros negativos
    assert add(-4, -6) == -10


def test_c6_r1():
    # [R1/normal] Soma de número negativo com positivo resultando em valor positivo
    assert add(-3, 8) == 5


def test_c7_r1():
    # [R1/normal] Soma de número negativo com positivo resultando em valor negativo
    assert add(3, -8) == -5


def test_c8_r1():
    # [R1/normal] Soma com cancelamento até zero (x + (-x))
    assert add(9, -9) == 0


def test_c9_r1():
    # [R1/fronteira] Soma de inteiros grandes além de 32 bits, sem overflow
    assert add(2**31 - 1, 1) == 2**31


def test_c10_r1():
    # [R1/fronteira] Soma de inteiros muito grandes (precisão arbitrária)
    assert add(10**30, 10**30) == 2*10**30


def test_c11_r1():
    # [R1/fronteira] Soma de inteiros muito negativos (precisão arbitrária)
    assert add(-10**30, -1) == -10**30 - 1
