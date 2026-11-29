"""Testes gerados pela condição B (agente) para hef024_largest_divisor."""

import math

import pytest

from alvo import largest_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o maior divisor próprio de 15 é 5
    assert largest_divisor(15) == 5


def test_c2_r1():
    # [R1/normal] Número composto par: o maior divisor próprio de 100 é 50
    assert largest_divisor(100) == 50


def test_c3_r1():
    # [R1/normal] Maior divisor próprio de 12 é 6, resultado menor que n
    assert largest_divisor(12) == 6


def test_c4_r1():
    # [R1/normal] Maior divisor próprio de 36 é 18
    assert largest_divisor(36) == 18


def test_c5_r1():
    # [R1/fronteira] Menor número composto: 4 tem divisor próprio 2
    assert largest_divisor(4) == 2


def test_c6_r1():
    # [R1/fronteira] Número primo 7: o único divisor menor que n que divide n é 1
    assert largest_divisor(7) == 1


def test_c7_r1():
    # [R1/fronteira] Número 2 (primo): o único divisor menor que n é 1
    assert largest_divisor(2) == 1


def test_c8_r1():
    # [R1/normal] Quadrado perfeito 9: maior divisor próprio é 3
    assert largest_divisor(9) == 3


def test_c9_r1():
    # [R1/normal] Potência de dois 1024: maior divisor próprio é 512
    assert largest_divisor(1024) == 512


def test_c10_r1():
    # [R1/normal] Número grande composto: resultado é n/2 quando n é par
    assert largest_divisor(1000000) == 500000


def test_c11_r1():
    # [R1/normal] Número grande ímpar composto 25: maior divisor próprio é 5
    assert largest_divisor(25) == 5
