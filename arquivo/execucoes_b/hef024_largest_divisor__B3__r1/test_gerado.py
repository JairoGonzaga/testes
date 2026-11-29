"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef024_largest_divisor."""

import math

import pytest

from alvo import largest_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 tem divisor próprio maior 5
    r = largest_divisor(15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c2_r1():
    # [R1/normal] Número composto par simples: maior divisor próprio de 10 é 5
    r = largest_divisor(10)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/normal] Potência de dois: maior divisor próprio de 8 é 4
    r = largest_divisor(8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c4_r1():
    # [R1/normal] Quadrado perfeito: maior divisor próprio de 9 é 3
    r = largest_divisor(9)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c5_r1():
    # [R1/normal] Número com vários fatores: 12 tem maior divisor próprio 6
    r = largest_divisor(12)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c6_r1():
    # [R1/normal] Número com vários fatores: 100
    r = largest_divisor(100)
    assert type(r).__name__ == 'int'
    assert r == 50


def test_c7_r1():
    # [R1/normal] Número com vários fatores: 36
    r = largest_divisor(36)
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c8_r1():
    # [R1/normal] Produto de primos distintos: 21 = 3*7
    r = largest_divisor(21)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c9_r1():
    # [R1/normal] Produto de primos distintos: 35 = 5*7
    r = largest_divisor(35)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c10_r1():
    # [R1/normal] Cubo de primo: 27 tem maior divisor próprio 9
    r = largest_divisor(27)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c11_r1():
    # [R1/normal] Número com muitos divisores: 60
    r = largest_divisor(60)
    assert type(r).__name__ == 'int'
    assert r == 30


def test_c12_r1():
    # [R1/normal] Número com muitos divisores: 48
    r = largest_divisor(48)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c13_r1():
    # [R1/fronteira] Menor número composto: 4 (divisor próprio 2)
    r = largest_divisor(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] Primo pequeno: 3, único divisor próprio é 1
    r = largest_divisor(3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Primo: 2, menor número primo
    r = largest_divisor(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Limite inferior do domínio: n=1, nenhum divisor menor que n é definido pela regra
    r = largest_divisor(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/normal] Primo maior: 13 não tem divisor próprio além de 1
    r = largest_divisor(13)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/normal] Número composto ímpar: 45 tem maior divisor próprio 15
    r = largest_divisor(45)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c19_r1():
    # [R1/normal] Número grande pequeno: 64 tem maior divisor próprio 32
    r = largest_divisor(64)
    assert type(r).__name__ == 'int'
    assert r == 32


def test_c20_r1():
    # [R1/normal] Número com fator 2 e 3: 18 tem maior divisor próprio 9
    r = largest_divisor(18)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c21_r1():
    # [R1/normal] Número composto: 77 = 7*11
    r = largest_divisor(77)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c22_r1():
    # [R1/normal] Número composto: 50
    r = largest_divisor(50)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c23_r1():
    # [R1/normal] Número composto: 24
    r = largest_divisor(24)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c24_r1():
    # [R1/normal] Número composto: 30
    r = largest_divisor(30)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c25_r1():
    # [R1/invalida] Entrada zero: fora do domínio, regras não definem o resultado
    r = largest_divisor(0)
    assert type(r).__name__ == 'int'
    assert r == 1
