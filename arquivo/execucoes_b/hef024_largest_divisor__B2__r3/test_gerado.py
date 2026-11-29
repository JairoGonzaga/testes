"""Testes gerados pela condição B2 (agente v2) para hef024_largest_divisor."""

import math

import pytest

from alvo import largest_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior divisor próprio de 15 é 5
    assert largest_divisor(15) == 5


def test_c2_r1():
    # [R1/normal] Número primo: único divisor próprio é 1
    assert largest_divisor(7) == 1


def test_c3_r1():
    # [R1/normal] Maior divisor próprio de 10 é 5
    assert largest_divisor(10) == 5


def test_c4_r1():
    # [R1/normal] Maior divisor próprio de 12 é 6
    assert largest_divisor(12) == 6


def test_c5_r1():
    # [R1/normal] Maior divisor próprio de 100 é 50
    assert largest_divisor(100) == 50


def test_c6_r1():
    # [R1/normal] Maior divisor próprio de 9 é 3 (quadrado perfeito ímpar)
    assert largest_divisor(9) == 3


def test_c7_r1():
    # [R1/normal] Maior divisor próprio de 49 é 7
    assert largest_divisor(49) == 7


def test_c8_r1():
    # [R1/normal] Maior divisor próprio de 2 é 1
    assert largest_divisor(2) == 1


def test_c9_r1():
    # [R1/normal] Maior divisor próprio de 3 é 1
    assert largest_divisor(3) == 1


def test_c10_r1():
    # [R1/normal] Maior divisor próprio de 36 é 18
    assert largest_divisor(36) == 18


def test_c11_r1():
    # [R1/normal] Maior divisor próprio de 21 é 7
    assert largest_divisor(21) == 7


def test_c12_r1():
    # [R1/normal] Maior divisor próprio de 64 é 32
    assert largest_divisor(64) == 32


def test_c13_r1():
    # [R1/normal] Maior divisor próprio de 1000 é 500
    assert largest_divisor(1000) == 500


def test_c14_r1():
    # [R1/normal] Maior divisor próprio de 97 (primo maior) é 1
    assert largest_divisor(97) == 1


def test_c15_r1():
    # [R1/normal] Maior divisor próprio de 30 é 15
    assert largest_divisor(30) == 15


def test_c16_r1():
    # [R1/normal] Maior divisor próprio de 45 é 15
    assert largest_divisor(45) == 15


def test_c17_r1():
    # [R1/fronteira] Menor entrada com divisor próprio não trivial: 4 retorna 2
    assert largest_divisor(4) == 2


def test_c18_r1():
    # [R1/fronteira] Resultado é estritamente menor que n: para 6 retorna 3 (não 6)
    assert largest_divisor(6) == 3


def test_c19_r1():
    # [R1/fronteira] Entrada grande: 10**6 retorna 500000
    assert largest_divisor(10**6) == 500000


def test_c20_r1():
    # [R1/fronteira] Entrada grande com primo: 1000003 é primo, retorna 1
    assert largest_divisor(1000003) == 1


def test_c21_r1():
    # [R1/fronteira] Divisor próprio de 8 é 4 (potência de 2)
    assert largest_divisor(8) == 4


def test_c22_r1():
    # [R1/fronteira] Divisor próprio de 27 é 9
    assert largest_divisor(27) == 9
