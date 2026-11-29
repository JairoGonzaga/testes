"""Testes gerados pela condição B (agente) para hef049_modp."""

import math

import pytest

from alvo import modp


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 5 = 3
    assert modp(3, 5) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com expoente grande: 2^1101 mod 101 = 2
    assert modp(1101, 101) == 2


def test_c3_r1():
    # [R1/fronteira] Expoente zero: 2^0 = 1, resultado 1 independente do módulo
    assert modp(0, 101) == 1


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 11 = 8
    assert modp(3, 11) == 8


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 2^100 mod 101 = 1
    assert modp(100, 101) == 1


def test_c6_r1():
    # [R1/fronteira] Expoente 1: 2^1 mod p = 2 para p > 2
    assert modp(1, 7) == 2


def test_c7_r1():
    # [R1/fronteira] Módulo 1: qualquer valor módulo 1 é 0
    assert modp(5, 1) == 0


def test_c8_r1():
    # [R1/normal] Expoente com resultado conhecido: 2^10 = 1024, 1024 mod 1000 = 24
    assert modp(10, 1000) == 24


def test_c9_r1():
    # [R1/fronteira] Expoente muito grande (além de 2^64) sem overflow: resultado deve estar em [0, p)
    assert modp(10**18, 1000000007) == 445582097
