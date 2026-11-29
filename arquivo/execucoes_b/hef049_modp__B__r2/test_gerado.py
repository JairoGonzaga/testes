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
    # [R1/fronteira] Expoente zero: 2^0 = 1, resultado 1 mod 101
    assert modp(0, 101) == 1


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 11 = 8
    assert modp(3, 11) == 8


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 2^100 mod 101 = 1
    assert modp(100, 101) == 1
