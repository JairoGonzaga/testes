"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef059_largest_prime_factor."""

import math

import pytest

from alvo import largest_prime_factor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 13195 = 5 x 7 x 13 x 29, maior primo fator 29
    r = largest_prime_factor(13195)
    assert type(r).__name__ == 'int'
    assert r == 29


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 2048 = 2^11, maior primo fator 2
    r = largest_prime_factor(2048)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Composto simples de dois primos distintos: 6 = 2 x 3
    r = largest_prime_factor(6)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] Quadrado de primo: 9 = 3^2
    r = largest_prime_factor(9)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c5_r1():
    # [R1/normal] Potência de primo maior: 25 = 5^2
    r = largest_prime_factor(25)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c6_r1():
    # [R1/normal] Produto de três primos pequenos: 30 = 2 x 3 x 5
    r = largest_prime_factor(30)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c7_r1():
    # [R1/normal] Maior primo fator aparece antes de fatores menores: 12 = 2^2 x 3
    r = largest_prime_factor(12)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Fator primo grande com fator pequeno: 35 = 5 x 7
    r = largest_prime_factor(35)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c9_r1():
    # [R1/normal] Composto com primo repetido e primo maior: 45 = 3^2 x 5
    r = largest_prime_factor(45)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c10_r1():
    # [R1/normal] Maior primo fator é o último primo: 100 = 2^2 x 5^2
    r = largest_prime_factor(100)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c11_r1():
    # [R1/normal] Composto com primos maiores em sequência: 77 = 7 x 11
    r = largest_prime_factor(77)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c12_r1():
    # [R1/normal] Potência de dois: 16 = 2^4, resultado 2
    r = largest_prime_factor(16)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/normal] Menor composto ímpar: 9 deve retornar 3
    r = largest_prime_factor(15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c14_r1():
    # [R1/normal] Composto grande pequeno: 91 = 7 x 13
    r = largest_prime_factor(91)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c15_r1():
    # [R1/normal] Composto com três primos ímpares: 105 = 3 x 5 x 7
    r = largest_prime_factor(105)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c16_r1():
    # [R1/fronteira] Menor valor permitido pela regra n > 1 e não primo: n = 4 = 2^2
    r = largest_prime_factor(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] Valor logo acima do menor composto: n = 8 = 2^3
    r = largest_prime_factor(8)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Composto de dois primos iguais no limite inferior: n = 49 = 7^2
    r = largest_prime_factor(49)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c19_r1():
    # [R1/fronteira] Composto logo abaixo de um quadrado de primo: n = 24 = 2^3 x 3
    r = largest_prime_factor(24)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c20_r1():
    # [R1/fronteira] Composto logo acima de um quadrado de primo: n = 10 = 2 x 5
    r = largest_prime_factor(10)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c21_r1():
    # [R1/invalida] Entrada primo (fora do contrato da docstring, que pressupõe não primo): n = 7
    r = largest_prime_factor(7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c22_r1():
    # [R1/invalida] Entrada 1 (fora do contrato n > 1): n = 1
    r = largest_prime_factor(1)
    assert type(r).__name__ == 'NoneType'
    assert r == None
