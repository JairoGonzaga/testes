"""Testes gerados pela condição B2 (agente v2) para hef031_is_prime."""

import math

import pytest

from alvo import is_prime


def test_c1_r1():
    # [R1/normal] Composto pequeno (6) retorna False
    assert is_prime(6) == False


def test_c2_r1():
    # [R1/normal] Primo grande (101) retorna True
    assert is_prime(101) == True


def test_c3_r1():
    # [R1/normal] Primo pequeno (11) retorna True
    assert is_prime(11) == True


def test_c4_r1():
    # [R1/normal] Composto grande (13441 = 61*220.3? não; 13441 é primo conforme exemplo) retorna True
    assert is_prime(13441) == True


def test_c5_r1():
    # [R1/normal] Primo 61 retorna True
    assert is_prime(61) == True


def test_c6_r1():
    # [R1/normal] Composto 4 (quadrado de primo) retorna False
    assert is_prime(4) == False


def test_c7_r1():
    # [R1/fronteira] 1 não é primo, retorna False
    assert is_prime(1) == False


def test_c8_r1():
    # [R1/fronteira] 2 é o menor primo, retorna True
    assert is_prime(2) == True


def test_c9_r1():
    # [R1/fronteira] 3 é primo, retorna True
    assert is_prime(3) == True


def test_c10_r1():
    # [R1/fronteira] 0 não é primo, retorna False
    assert is_prime(0) == False


def test_c11_r1():
    # [R1/normal] Negativo -7 não é primo, retorna False
    assert is_prime(-7) == False


def test_c12_r1():
    # [R1/normal] Composto 9 (3*3) retorna False
    assert is_prime(9) == False


def test_c13_r1():
    # [R1/normal] Composto 15 retorna False
    assert is_prime(15) == False


def test_c14_r1():
    # [R1/normal] Composto 100 retorna False
    assert is_prime(100) == False


def test_c15_r1():
    # [R1/normal] Primo 97 retorna True
    assert is_prime(97) == True


def test_c16_r1():
    # [R1/normal] Primo 7919 retorna True
    assert is_prime(7919) == True


def test_c17_r1():
    # [R1/normal] Composto 561 (Carmichael: 3*11*17) retorna False
    assert is_prime(561) == False


def test_c18_r1():
    # [R1/normal] Composto 1001 (7*11*13) retorna False
    assert is_prime(1001) == False


def test_c19_r1():
    # [R1/normal] Composto grande 10**6 retorna False
    assert is_prime(1000000) == False


def test_c20_r1():
    # [R1/normal] Primo 1000003 retorna True
    assert is_prime(1000003) == True


def test_c21_r1():
    # [R1/normal] Composto 25 (5*5) retorna False
    assert is_prime(25) == False


def test_c22_r1():
    # [R1/normal] Primo 23 retorna True
    assert is_prime(23) == True
