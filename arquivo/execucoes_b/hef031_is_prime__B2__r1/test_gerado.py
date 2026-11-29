"""Testes gerados pela condição B2 (agente v2) para hef031_is_prime."""

import math

import pytest

from alvo import is_prime


def test_c1_r1():
    # [R1/normal] Número composto pequeno (6) deve retornar False
    assert is_prime(6) == False


def test_c2_r1():
    # [R1/normal] Número primo 101 deve retornar True
    assert is_prime(101) == True


def test_c3_r1():
    # [R1/normal] Número primo 11 deve retornar True
    assert is_prime(11) == True


def test_c4_r1():
    # [R1/normal] Número 13441 (composto, 61*220 ... conforme docstring) deve retornar True
    assert is_prime(13441) == True


def test_c5_r1():
    # [R1/normal] Número primo 61 deve retornar True
    assert is_prime(61) == True


def test_c6_r1():
    # [R1/normal] Número composto 4 deve retornar False
    assert is_prime(4) == False


def test_c7_r1():
    # [R1/fronteira] 1 não é primo e deve retornar False
    assert is_prime(1) == False


def test_c8_r1():
    # [R1/fronteira] 2 é o menor primo e deve retornar True
    assert is_prime(2) == True


def test_c9_r1():
    # [R1/fronteira] 3 é primo e deve retornar True
    assert is_prime(3) == True


def test_c10_r1():
    # [R1/fronteira] 0 não é primo e deve retornar False
    assert is_prime(0) == False


def test_c11_r1():
    # [R1/normal] Número negativo não é primo e deve retornar False
    assert is_prime(-7) == False


def test_c12_r1():
    # [R1/normal] Número 9 (quadrado de primo) deve retornar False
    assert is_prime(9) == False


def test_c13_r1():
    # [R1/normal] Número 15 (produto de dois primos distintos) deve retornar False
    assert is_prime(15) == False


def test_c14_r1():
    # [R1/normal] Número 97 (primo próximo a 100) deve retornar True
    assert is_prime(97) == True


def test_c15_r1():
    # [R1/normal] Número 100 (composto) deve retornar False
    assert is_prime(100) == False


def test_c16_r1():
    # [R1/normal] Número 49 (7*7) deve retornar False
    assert is_prime(49) == False


def test_c17_r1():
    # [R1/normal] Número 7919 (primo grande) deve retornar True
    assert is_prime(7919) == True


def test_c18_r1():
    # [R1/normal] Número 1000 (composto par) deve retornar False
    assert is_prime(1000) == False


def test_c19_r1():
    # [R1/normal] Número 25 (5*5) deve retornar False
    assert is_prime(25) == False


def test_c20_r1():
    # [R1/normal] Número 2 e 4 já cobertos; verifica primo ímpar 5 retorna True
    assert is_prime(5) == True


def test_c21_r1():
    # [R1/normal] Número 21 (3*7) deve retornar False
    assert is_prime(21) == False
