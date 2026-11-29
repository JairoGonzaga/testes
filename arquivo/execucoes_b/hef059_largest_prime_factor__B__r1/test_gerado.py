"""Testes gerados pela condição B (agente) para hef059_largest_prime_factor."""

import math

import pytest

from alvo import largest_prime_factor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior fator primo de 13195 (5*7*13*29) é 29
    assert largest_prime_factor(13195) == 29


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 2048 = 2^11, maior fator primo é 2
    assert largest_prime_factor(2048) == 2


def test_c3_r1():
    # [R1/normal] Composto de dois primos distintos: 6 = 2*3, maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_c4_r1():
    # [R1/normal] Quadrado de primo: 49 = 7^2, maior fator primo é 7
    assert largest_prime_factor(49) == 7


def test_c5_r1():
    # [R1/normal] Potência de 3 com fator grande ausente de primos maiores: 81 = 3^4, maior fator primo é 3
    assert largest_prime_factor(81) == 3


def test_c6_r1():
    # [R1/normal] Composto com fator primo grande no final: 100 = 2^2*5^2, maior fator primo é 5
    assert largest_prime_factor(100) == 5


def test_c7_r1():
    # [R1/normal] Composto em que o maior primo aparece por último na fatoração: 91 = 7*13, maior fator primo é 13
    assert largest_prime_factor(91) == 13


def test_c8_r1():
    # [R1/normal] Entrada grande com dois primos grandes: 600851475143 = 71*839*1471*6857, maior fator primo é 6857
    assert largest_prime_factor(600851475143) == 6857


def test_c9_r1():
    # [R1/fronteira] Menor composto válido (n > 1 e não primo): 4 = 2^2, maior fator primo é 2
    assert largest_prime_factor(4) == 2


def test_c10_r1():
    # [R1/fronteira] Potência de 2 no limite inferior de potências: 16 = 2^4, maior fator primo é 2
    assert largest_prime_factor(16) == 2
