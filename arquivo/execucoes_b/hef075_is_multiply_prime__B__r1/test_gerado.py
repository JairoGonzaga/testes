"""Testes gerados pela condição B (agente) para hef075_is_multiply_prime."""

import math

import pytest

from alvo import is_multiply_prime


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 30 = 2 * 3 * 5, produto de 3 primos, deve retornar True
    assert is_multiply_prime(30) == True


def test_c2_r1():
    # [R1/normal] 8 = 2 * 2 * 2, produto de 3 primos (repetidos), deve retornar True
    assert is_multiply_prime(8) == True


def test_c3_r1():
    # [R1/normal] 12 = 2 * 2 * 3, produto de 3 primos com repetição, deve retornar True
    assert is_multiply_prime(12) == True


def test_c4_r1():
    # [R1/normal] 42 = 2 * 3 * 7, produto de 3 primos, deve retornar True
    assert is_multiply_prime(42) == True


def test_c5_r1():
    # [R1/normal] 27 = 3 * 3 * 3, produto de 3 primos iguais, deve retornar True
    assert is_multiply_prime(27) == True


def test_c6_r1():
    # [R1/normal] 7 é primo, não é produto de 3 primos, deve retornar False
    assert is_multiply_prime(7) == False


def test_c7_r1():
    # [R1/normal] 6 = 2 * 3 é produto de apenas 2 primos, deve retornar False
    assert is_multiply_prime(6) == False


def test_c8_r1():
    # [R1/normal] 16 = 2 * 2 * 2 * 2 é produto de 4 primos, deve retornar False
    assert is_multiply_prime(16) == False


def test_c9_r1():
    # [R1/normal] 60 = 2 * 2 * 3 * 5 é produto de 4 primos, deve retornar False
    assert is_multiply_prime(60) == False


def test_c10_r1():
    # [R1/normal] 98 = 2 * 7 * 7 é produto de 3 primos, deve retornar True
    assert is_multiply_prime(98) == True


def test_c11_r1():
    # [R1/normal] 78 = 2 * 3 * 13 é produto de 3 primos, deve retornar True
    assert is_multiply_prime(78) == True


def test_c12_r1():
    # [R1/fronteira] Limite superior válido (a < 100): 99 = 3 * 3 * 11, deve retornar True
    assert is_multiply_prime(99) == True


def test_c13_r1():
    # [R1/fronteira] Menor entrada possível: 2 é primo, não é produto de 3 primos, deve retornar False
    assert is_multiply_prime(2) == False


def test_c14_r1():
    # [R1/fronteira] Valor 1 não é produto de 3 primos, deve retornar False
    assert is_multiply_prime(1) == False


def test_c15_r1():
    # [R1/fronteira] Valor 8 é o menor cubo de primo com 3 fatores, deve retornar True
    assert is_multiply_prime(8) == True


def test_c16_r1():
    # [R1/normal] Número 0 não é produto de primos, deve retornar False
    assert is_multiply_prime(0) == False


def test_c17_r1():
    # [R1/normal] Número 4 = 2 * 2 tem apenas 2 fatores primos, deve retornar False
    assert is_multiply_prime(4) == False


def test_c18_r1():
    # [R1/normal] Número 9 = 3 * 3 tem apenas 2 fatores primos, deve retornar False
    assert is_multiply_prime(9) == False


def test_c19_r1():
    # [R1/normal] Número 50 = 2 * 5 * 5 é produto de 3 primos, deve retornar True
    assert is_multiply_prime(50) == True


def test_c20_r1():
    # [R1/normal] Número 90 = 2 * 3 * 3 * 5 tem 4 fatores primos, deve retornar False
    assert is_multiply_prime(90) == False
