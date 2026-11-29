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
    # [R1/normal] Composto com dois fatores primos distintos: 6 = 2*3, maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_c4_r1():
    # [R1/normal] Composto em que o maior fator primo é o último da fatoração: 15 = 3*5, resultado 5
    assert largest_prime_factor(15) == 5


def test_c5_r1():
    # [R1/normal] Potência de primo ímpar: 27 = 3^3, maior fator primo é 3
    assert largest_prime_factor(27) == 3


def test_c6_r1():
    # [R1/normal] Quadrado de primo: 49 = 7^2, maior fator primo é 7
    assert largest_prime_factor(49) == 7


def test_c7_r1():
    # [R1/normal] Fatores primos não ordenados na fatoração: 600 = 2^3*3*5^2, maior fator primo é 5
    assert largest_prime_factor(600) == 5


def test_c8_r1():
    # [R1/normal] Composto grande com fator primo grande: 2*1000003 (resultado é o primo maior)
    assert largest_prime_factor(2000006) == 1000003


def test_c9_r1():
    # [R1/fronteira] Menor entrada válida composta (n = 4, logo após o limite n > 1 e não primo): 4 = 2^2, resultado 2
    assert largest_prime_factor(4) == 2


def test_c10_r1():
    # [R1/fronteira] Menor composto ímpar (9 = 3^2), verifica fatoração quando não há fator 2
    assert largest_prime_factor(9) == 3
