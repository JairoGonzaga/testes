"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef031_is_prime."""

import math

import pytest

from alvo import is_prime


def test_c1_r1():
    # [R1/normal] número composto pequeno (6) deve retornar False
    r = is_prime(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] número primo primo pequeno (11) deve retornar True
    r = is_prime(11)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] primo maior (61) deve retornar True
    r = is_prime(61)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] primo maior (101) deve retornar True
    r = is_prime(101)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] composto maior (13441 = 61*220.3? usar 91 = 7*13) deve retornar False
    r = is_prime(91)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] composto pequeno par (4) deve retornar False
    r = is_prime(4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] composto com fatores primos iguais (9 = 3*3) deve retornar False
    r = is_prime(9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] composto ímpar (15) deve retornar False
    r = is_prime(15)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] primo ímpar pequeno (7) deve retornar True
    r = is_prime(7)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] primo ímpar pequeno (13) deve retornar True
    r = is_prime(13)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] composto quadrado de primo (25 = 5*5) deve retornar False
    r = is_prime(25)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] composto de dois primos (21 = 3*7) deve retornar False
    r = is_prime(21)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] primo grande pequeno-ish (97) deve retornar True
    r = is_prime(97)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] composto pares maior (100) deve retornar False
    r = is_prime(100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] limite inferior: 1 não é primo e deve retornar False
    r = is_prime(1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] menor primo (2) deve retornar True
    r = is_prime(2)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] logo acima do menor primo (3) deve retornar True
    r = is_prime(3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] zero, abaixo do limite de primos, deve retornar False
    r = is_prime(0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] número negativo está fora do domínio de primos naturais, mas a regra define apenas que deve ser não-primo; testamos retorno False
    r = is_prime(-7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] primo de dois dígitos (89) deve retornar True
    r = is_prime(89)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] composto de dois dígitos (49 = 7*7) deve retornar False
    r = is_prime(49)
    assert type(r).__name__ == 'bool'
    assert r == False
