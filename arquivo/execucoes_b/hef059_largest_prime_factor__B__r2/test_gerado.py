"""Testes gerados pela condição B (agente) para hef059_largest_prime_factor."""

import math

import pytest

from alvo import largest_prime_factor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior fator primo de 13195 (5·7·13·29) é 29
    assert largest_prime_factor(13195) == 29


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 2048 = 2^11, maior fator primo é 2
    assert largest_prime_factor(2048) == 2


def test_c3_r1():
    # [R1/normal] Número composto de dois primos distintos: 6 = 2·3, maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_c4_r1():
    # [R1/normal] Composto pequeno com fator primo maior que a raiz: 15 = 3·5, maior fator primo é 5
    assert largest_prime_factor(15) == 5


def test_c5_r1():
    # [R1/normal] Potência de primo ímpar: 27 = 3^3, maior fator primo é 3
    assert largest_prime_factor(27) == 3


def test_c6_r1():
    # [R1/normal] Fator primo grande com fator pequeno: 2·(10007) = 20014, maior fator primo é 10007
    assert largest_prime_factor(20014) == 10007


def test_c7_r1():
    # [R1/fronteira] Menor composto válido (n = 4 = 2^2), maior fator primo é 2
    assert largest_prime_factor(4) == 2


def test_c8_r1():
    # [R1/normal] Múltiplos de primos distintos repetidos: 600 = 2^3·3·5^2, maior fator primo é 5
    assert largest_prime_factor(600) == 5
