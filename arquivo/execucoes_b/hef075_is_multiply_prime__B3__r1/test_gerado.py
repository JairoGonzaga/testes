"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef075_is_multiply_prime."""

import math

import pytest

from alvo import is_multiply_prime


def test_c1_r1():
    # [R1/normal] Produto de 3 primos distintos (30 = 2*3*5) deve ser verdadeiro
    r = is_multiply_prime(30)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Produto de 3 primos iguais (8 = 2*2*2) deve ser verdadeiro
    r = is_multiply_prime(8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Produto de 3 primos com repetição (12 = 2*2*3)
    r = is_multiply_prime(12)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Produto de 3 primos (27 = 3*3*3)
    r = is_multiply_prime(27)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Produto de 3 primos (42 = 2*3*7)
    r = is_multiply_prime(42)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Produto de 3 primos (66 = 2*3*11)
    r = is_multiply_prime(66)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Produto de 3 primos (78 = 2*3*13)
    r = is_multiply_prime(78)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Produto de 2 primos (6 = 2*3) deve ser falso
    r = is_multiply_prime(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Primo isolado (7) deve ser falso
    r = is_multiply_prime(7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] Produto de 4 primos (16 = 2*2*2*2) deve ser falso
    r = is_multiply_prime(16)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] Número composto com 3 fatores mas não primos (4 = 2*2 apenas dois fatores)
    r = is_multiply_prime(4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Produto de 3 não-primos (8 já coberto; 36 = 2*2*3*3 tem 4 fatores) deve ser falso
    r = is_multiply_prime(36)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Número 1 não é produto de 3 primos
    r = is_multiply_prime(1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Número 0 não é produto de 3 primos
    r = is_multiply_prime(0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Limite superior válido: 99 (9*11, dois fatores) deve ser falso
    r = is_multiply_prime(99)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Limite superior: 98 (2*7*7) deve ser verdadeiro
    r = is_multiply_prime(98)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Limite inferior: 2 (primo) deve ser falso
    r = is_multiply_prime(2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] Menor produto de 3 primos: 8 já coberto; 9 (3*3) tem apenas dois fatores
    r = is_multiply_prime(9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] Próximo ao limite: 50 (2*5*5) deve ser verdadeiro
    r = is_multiply_prime(50)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/fronteira] Próximo ao limite: 90 (2*3*3*5) tem 4 fatores deve ser falso
    r = is_multiply_prime(90)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] Entrada negativa fora do domínio (-30); regras não definem resultado
    r = is_multiply_prime(-30)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/invalida] Entrada não inteira (float 30.5) fora do domínio
    r = is_multiply_prime(30.5)
    assert type(r).__name__ == 'bool'
    assert r == False
