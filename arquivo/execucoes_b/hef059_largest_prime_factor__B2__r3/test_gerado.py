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
    # [R1/normal] Menor composto válido 4 = 2*2; maior fator primo é 2
    assert largest_prime_factor(4) == 2


def test_c4_r1():
    # [R1/normal] 6 = 2*3; maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_c5_r1():
    # [R1/normal] 9 = 3*3; maior fator primo é 3
    assert largest_prime_factor(9) == 3


def test_c6_r1():
    # [R1/normal] 15 = 3*5; maior fator primo é 5
    assert largest_prime_factor(15) == 5


def test_c7_r1():
    # [R1/normal] 21 = 3*7; maior fator primo é 7
    assert largest_prime_factor(21) == 7


def test_c8_r1():
    # [R1/normal] 100 = 2^2*5^2; maior fator primo é 5
    assert largest_prime_factor(100) == 5


def test_c9_r1():
    # [R1/normal] 600851475143 (Project Euler #3) tem maior fator primo 6857
    assert largest_prime_factor(600851475143) == 6857


def test_c10_r1():
    # [R1/normal] Potência de primo ímpar: 3^5 = 243; maior fator primo é 3
    assert largest_prime_factor(243) == 3


def test_c11_r1():
    # [R1/normal] Produto de dois primos ímpares próximos: 11*13 = 143; resultado 13
    assert largest_prime_factor(143) == 13


def test_c12_r1():
    # [R1/normal] Produto de três primos distintos 2*3*5 = 30; resultado 5
    assert largest_prime_factor(30) == 5


def test_c13_r1():
    # [R1/normal] Maior fator primo é o maior dos fatores, não o último encontrado: 2*17*3 = 102; resultado 17
    assert largest_prime_factor(102) == 17


def test_c14_r1():
    # [R1/normal] Composto grande com fator primo grande: 2*1000003 = 2000006; resultado 1000003
    assert largest_prime_factor(2000006) == 1000003


def test_c15_r1():
    # [R1/normal] Potência de 2 grande: 2^20 = 1048576; resultado 2
    assert largest_prime_factor(1048576) == 2


def test_c16_r1():
    # [R1/normal] Quadrado de primo grande: 997^2 = 994009; resultado 997
    assert largest_prime_factor(994009) == 997


def test_c17_r1():
    # [R1/normal] Composto com fatores 2*2*3*3*5*5 = 900; resultado 5
    assert largest_prime_factor(900) == 5


def test_c18_r1():
    # [R1/normal] Composto ímpar com primo grande: 7*7*11 = 539; resultado 11
    assert largest_prime_factor(539) == 11


def test_c19_r1():
    # [R1/fronteira] Limite inferior válido n=2 (primo, fora do domínio da R1: n>1 e não primo) — não testado aqui; usa-se o menor composto n=4 (C3). Fronteira superior do fator: 2*p com p primo grande 104729 = 209458
    assert largest_prime_factor(209458) == 104729


def test_c20_r1():
    # [R1/fronteira] Composto de dois fatores primos iguais grandes: 65537^2 = 4295098369; resultado 65537
    assert largest_prime_factor(4295098369) == 65537


def test_c21_r1():
    # [R1/fronteira] Composto com fator 2 e primo de 2 dígitos: 2*97 = 194; resultado 97
    assert largest_prime_factor(194) == 97


def test_c22_r1():
    # [R1/fronteira] Par de primos consecutivos: 89*97 = 8633; resultado 97
    assert largest_prime_factor(8633) == 97


def test_c23_r1():
    # [R1/fronteira] Composto de primo grande com potência de 2: 2^3*3^3*2... 2^4*31 = 496; resultado 31
    assert largest_prime_factor(496) == 31
