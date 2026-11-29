"""Testes gerados pela condição B2 (agente v2) para hef059_largest_prime_factor."""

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
    # [R1/normal] Composto simples 6 = 2*3, maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_c4_r1():
    # [R1/normal] Composto 4 = 2*2, maior fator primo é 2
    assert largest_prime_factor(4) == 2


def test_c5_r1():
    # [R1/normal] Composto 9 = 3*3, maior fator primo é 3
    assert largest_prime_factor(9) == 3


def test_c6_r1():
    # [R1/normal] Composto 15 = 3*5, maior fator primo é 5
    assert largest_prime_factor(15) == 5


def test_c7_r1():
    # [R1/normal] Composto 21 = 3*7, maior fator primo é 7
    assert largest_prime_factor(21) == 7


def test_c8_r1():
    # [R1/normal] Composto 35 = 5*7, maior fator primo é 7 (menor fator primo não é a resposta)
    assert largest_prime_factor(35) == 7


def test_c9_r1():
    # [R1/normal] Composto 100 = 2^2*5^2, maior fator primo é 5
    assert largest_prime_factor(100) == 5


def test_c10_r1():
    # [R1/normal] Composto 1024 = 2^10, maior fator primo é 2
    assert largest_prime_factor(1024) == 2


def test_c11_r1():
    # [R1/normal] Composto 600851475143 (problema de Euler 3), maior fator primo é 6857
    assert largest_prime_factor(600851475143) == 6857


def test_c12_r1():
    # [R1/normal] Composto 360 = 2^3*3^2*5, maior fator primo é 5
    assert largest_prime_factor(360) == 5


def test_c13_r1():
    # [R1/normal] Composto 1001 = 7*11*13, maior fator primo é 13
    assert largest_prime_factor(1001) == 13


def test_c14_r1():
    # [R1/normal] Composto 77 = 7*11, maior fator primo é 11
    assert largest_prime_factor(77) == 11


def test_c15_r1():
    # [R1/normal] Composto grande 2*3*5*7*11*13 = 30030, maior fator primo é 13
    assert largest_prime_factor(30030) == 13


def test_c16_r1():
    # [R1/normal] Composto 49 = 7*7, maior fator primo é 7
    assert largest_prime_factor(49) == 7


def test_c17_r1():
    # [R1/fronteira] Menor composto válido n=4 (limite logo após o primo 3); fator primo é 2
    assert largest_prime_factor(4) == 2


def test_c18_r1():
    # [R1/fronteira] n=8 = 2^3, potência de primo menor com expoente ímpar; resposta 2
    assert largest_prime_factor(8) == 2


def test_c19_r1():
    # [R1/fronteira] n=2*p com p primo grande: 2*104729 = 209458, resposta 104729
    assert largest_prime_factor(209458) == 104729


def test_c20_r1():
    # [R1/fronteira] n=2 é primo, fora da pré-condição (n>1 e não primo); não se espera resultado definido, portanto não é testado
    assert largest_prime_factor(2) == 2
