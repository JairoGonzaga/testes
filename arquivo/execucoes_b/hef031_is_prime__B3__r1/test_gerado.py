"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef031_is_prime."""

import math

import pytest

from alvo import is_prime


def test_c1_r1():
    # [R1/normal] Número composto pequeno (6) deve retornar False
    r = is_prime(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Primo de dois dígitos (11) deve retornar True
    r = is_prime(11)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Primo de três dígitos (101) deve retornar True
    r = is_prime(101)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Primo (61) deve retornar True
    r = is_prime(61)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Composto (4), quadrado de primo, deve retornar False
    r = is_prime(4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Composto (9), quadrado de primo ímpar, deve retornar False
    r = is_prime(9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Composto (15) produto de dois primos distintos deve retornar False
    r = is_prime(15)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Composto (21) deve retornar False
    r = is_prime(21)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Composto (100) deve retornar False
    r = is_prime(100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] Composto (49), quadrado de 7, deve retornar False
    r = is_prime(49)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] Primo (13) deve retornar True
    r = is_prime(13)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Primo (97), maior primo de dois dígitos, deve retornar True
    r = is_prime(97)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] Composto (91) = 7*13 deve retornar False
    r = is_prime(91)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Primo (7) deve retornar True
    r = is_prime(7)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Valor-limite inferior: 1 não é primo, deve retornar False
    r = is_prime(1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Menor primo (2) deve retornar True
    r = is_prime(2)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Logo acima do menor primo: 3 deve retornar True
    r = is_prime(3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Próximo ao limite: 0 não é primo, deve retornar False
    r = is_prime(0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] Entrada negativa: -7 não é primo, deve retornar False
    r = is_prime(-7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] Entrada negativa: -1 não é primo, deve retornar False
    r = is_prime(-1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] Composto (25), quadrado de 5, deve retornar False
    r = is_prime(25)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/normal] Primo (89) deve retornar True
    r = is_prime(89)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c24_r1():
    # [R1/normal] Composto (35) = 5*7 deve retornar False
    r = is_prime(35)
    assert type(r).__name__ == 'bool'
    assert r == False
