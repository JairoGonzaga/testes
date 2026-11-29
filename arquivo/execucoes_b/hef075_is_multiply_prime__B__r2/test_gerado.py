"""Testes gerados pela condição B (agente) para hef075_is_multiply_prime."""

import math

import pytest

from alvo import is_multiply_prime


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 30 = 2*3*5 é produto de 3 primos, deve retornar True
    assert is_multiply_prime(30) == True


def test_c2_r1():
    # [R1/normal] 8 = 2*2*2 é produto de 3 primos (com repetição), deve retornar True
    assert is_multiply_prime(8) == True


def test_c3_r1():
    # [R1/normal] 12 = 2*2*3 é produto de 3 primos, deve retornar True
    assert is_multiply_prime(12) == True


def test_c4_r1():
    # [R1/normal] 27 = 3*3*3 é produto de 3 primos iguais, deve retornar True
    assert is_multiply_prime(27) == True


def test_c5_r1():
    # [R1/normal] 60 = 2*2*3*5 tem 4 fatores primos, não é produto de exatamente 3 primos, deve retornar False
    assert is_multiply_prime(60) == False


def test_c6_r1():
    # [R1/normal] 7 é primo, não é produto de 3 primos, deve retornar False
    assert is_multiply_prime(7) == False


def test_c7_r1():
    # [R1/normal] 6 = 2*3 é produto de apenas 2 primos, deve retornar False
    assert is_multiply_prime(6) == False


def test_c8_r1():
    # [R1/normal] 15 = 3*5 é produto de apenas 2 primos, deve retornar False
    assert is_multiply_prime(15) == False


def test_c9_r1():
    # [R1/fronteira] Menor entrada possível (0): não é produto de 3 primos, deve retornar False
    assert is_multiply_prime(0) == False


def test_c10_r1():
    # [R1/fronteira] 1 não é primo nem produto de 3 primos, deve retornar False
    assert is_multiply_prime(1) == False


def test_c11_r1():
    # [R1/fronteira] Menor produto de 3 primos (2*2*2=8) já coberto; 2 é primo único, deve retornar False
    assert is_multiply_prime(2) == False


def test_c12_r1():
    # [R1/fronteira] Maior valor válido abaixo de 100: 99 = 3*3*11 é produto de 3 primos, deve retornar True
    assert is_multiply_prime(99) == True


def test_c13_r1():
    # [R1/fronteira] 98 = 2*7*7 é produto de 3 primos, deve retornar True
    assert is_multiply_prime(98) == True


def test_c14_r1():
    # [R1/fronteira] Valor 100 está fora do limite (a < 100) e não é tratado como válido pela regra; não há expectativa definida, caso omitido
    assert is_multiply_prime(100) == False
