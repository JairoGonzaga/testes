"""Testes gerados pela condição B (agente) para hef024_largest_divisor."""

import math

import pytest

from alvo import largest_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 possui como maior divisor próprio 5
    assert largest_divisor(15) == 5


def test_c2_r1():
    # [R1/normal] Número composto par: maior divisor próprio de 100 é 50
    assert largest_divisor(100) == 50


def test_c3_r1():
    # [R1/normal] Maior divisor próprio de 12 é 6
    assert largest_divisor(12) == 6


def test_c4_r1():
    # [R1/normal] Maior divisor próprio de 49 (quadrado de primo) é 7
    assert largest_divisor(49) == 7


def test_c5_r1():
    # [R1/fronteira] Menor entrada com divisor próprio: 4 divisível por 2, resultado 2
    assert largest_divisor(4) == 2


def test_c6_r1():
    # [R1/fronteira] Número primo 13 não tem divisor próprio exceto 1; o maior divisor menor que n é 1
    assert largest_divisor(13) == 1


def test_c7_r1():
    # [R1/fronteira] Número 2 é primo; o único divisor menor que ele e positivo é 1
    assert largest_divisor(2) == 1


def test_c8_r1():
    # [R1/normal] Número grande: 10**6 tem maior divisor próprio 500000
    assert largest_divisor(1000000) == 500000
