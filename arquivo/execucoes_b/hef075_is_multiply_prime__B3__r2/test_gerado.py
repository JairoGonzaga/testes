"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef075_is_multiply_prime."""

import math

import pytest

from alvo import is_multiply_prime


def test_c1_r1():
    # [R1/normal] 30 = 2*3*5, produto de 3 primos distintos (exemplo da docstring)
    r = is_multiply_prime(30)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] 8 = 2*2*2, produto de 3 primos com repetição
    r = is_multiply_prime(8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] 12 = 2*2*3, produto de 3 primos com repetição
    r = is_multiply_prime(12)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] 18 = 2*3*3, produto de 3 primos com repetição
    r = is_multiply_prime(18)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] 42 = 2*3*7, produto de 3 primos distintos
    r = is_multiply_prime(42)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] 70 = 2*5*7, produto de 3 primos distintos
    r = is_multiply_prime(70)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] 27 = 3*3*3, produto de 3 vezes o mesmo primo
    r = is_multiply_prime(27)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] 24 = 2*2*2*3, produto de 4 fatores primos (não é 3 primos)
    r = is_multiply_prime(24)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] 16 = 2*2*2*2, produto de 4 fatores primos iguais
    r = is_multiply_prime(16)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] 7 é primo, não é produto de 3 primos
    r = is_multiply_prime(7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] 15 = 3*5, produto de apenas 2 primos
    r = is_multiply_prime(15)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] 6 = 2*3, produto de apenas 2 primos
    r = is_multiply_prime(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] 45 = 3*3*5, produto de 3 primos com repetição
    r = is_multiply_prime(45)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] 98 = 2*7*7, produto de 3 primos com repetição
    r = is_multiply_prime(98)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] 66 = 2*3*11, produto de 3 primos distintos
    r = is_multiply_prime(66)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] valor 1 (produto vazio, não é produto de 3 primos)
    r = is_multiply_prime(1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] valor 2, primo isolado (limite inferior)
    r = is_multiply_prime(2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] valor 99 (limite superior, menor que 100): 99 = 3*3*11
    r = is_multiply_prime(99)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] valor 100 (fora do limite, a < 100): 100 = 2*2*5*5
    r = is_multiply_prime(100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] valor 90 próximo ao limite: 90 = 2*3*3*5 (4 fatores)
    r = is_multiply_prime(90)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] entrada zero (fora do domínio de inteiros positivos)
    r = is_multiply_prime(0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/invalida] entrada negativa (fora do domínio de inteiros positivos)
    r = is_multiply_prime(-30)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/invalida] entrada não inteira (float), fora do domínio
    r = is_multiply_prime(30.5)
    assert type(r).__name__ == 'bool'
    assert r == False
