"""Testes gerados pela condição B2 (agente v2) para hef059_largest_prime_factor."""

import math

import pytest

from alvo import largest_prime_factor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior fator primo de 13195 é 29
    assert largest_prime_factor(13195) == 29


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 2048 = 2^11, maior fator primo é 2
    assert largest_prime_factor(2048) == 2


def test_c3_r1():
    # [R1/normal] Número composto de dois primos distintos pequenos: 6 = 2*3, maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_c4_r1():
    # [R1/normal] Menor composto: 4 = 2*2, maior fator primo é 2
    assert largest_prime_factor(4) == 2


def test_c5_r1():
    # [R1/normal] Potência de primo ímpar: 27 = 3^3, maior fator primo é 3
    assert largest_prime_factor(27) == 3


def test_c6_r1():
    # [R1/normal] Composto com fator primo maior que o menor: 15 = 3*5, maior fator primo é 5
    assert largest_prime_factor(15) == 5


def test_c7_r1():
    # [R1/normal] Fator primo grande no final: 35 = 5*7, maior fator primo é 7
    assert largest_prime_factor(35) == 7


def test_c8_r1():
    # [R1/normal] Composto com três fatores primos distintos: 30 = 2*3*5, maior fator primo é 5
    assert largest_prime_factor(30) == 5


def test_c9_r1():
    # [R1/normal] Múltiplo de 2 com fator primo grande: 98 = 2*7*7, maior fator primo é 7
    assert largest_prime_factor(98) == 7


def test_c10_r1():
    # [R1/normal] Composto com fator primo grande não múltiplo de pequenos primos: 91 = 7*13, maior fator primo é 13
    assert largest_prime_factor(91) == 13


def test_c11_r1():
    # [R1/normal] Potência de 2 maior: 1024 = 2^10, maior fator primo é 2
    assert largest_prime_factor(1024) == 2


def test_c12_r1():
    # [R1/normal] Produto de primos grandes: 143 = 11*13, maior fator primo é 13
    assert largest_prime_factor(143) == 13


def test_c13_r1():
    # [R1/normal] Composto com fator primo grande repetido: 600851475143 = 71*839*1471*6857, maior fator primo é 6857
    assert largest_prime_factor(600851475143) == 6857


def test_c14_r1():
    # [R1/normal] Quadrado de primo grande: 49 = 7^2, maior fator primo é 7
    assert largest_prime_factor(49) == 7


def test_c15_r1():
    # [R1/normal] Produto de três primos pequenos: 12 = 2^2*3, maior fator primo é 3
    assert largest_prime_factor(12) == 3


def test_c16_r1():
    # [R1/normal] Composto grande com fator 2 dominante: 1000 = 2^3*5^3, maior fator primo é 5
    assert largest_prime_factor(1000) == 5


def test_c17_r1():
    # [R1/normal] Número de Carmichael-like não primo: 561 = 3*11*17, maior fator primo é 17
    assert largest_prime_factor(561) == 17


def test_c18_r1():
    # [R1/normal] Composto com fator primo maior que a raiz: 2*101 = 202, maior fator primo é 101
    assert largest_prime_factor(202) == 101


def test_c19_r1():
    # [R1/fronteira] Limite inferior permitido n = 2 é primo, mas a regra exclui primos; caso do menor composto válido n = 4 já coberto; aqui n = 9 = 3^2 como fronteira de quadrado ímpar
    assert largest_prime_factor(9) == 3


def test_c20_r1():
    # [R1/fronteira] Fronteira de composto logo acima do menor primo: n = 8 = 2^3, maior fator primo é 2
    assert largest_prime_factor(8) == 2


def test_c21_r1():
    # [R1/fronteira] Fronteira com fator primo igual ao próprio quadrado da raiz: n = 25 = 5^2, maior fator primo é 5
    assert largest_prime_factor(25) == 5


def test_c22_r1():
    # [R1/fronteira] Fronteira: composto de dois primos consecutivos pequenos: 21 = 3*7, maior fator primo é 7
    assert largest_prime_factor(21) == 7
