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
    # [R1/normal] Composto com fator primo grande no fim: 15 = 3 x 5
    r = largest_prime_factor(15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c7_r1():
    # [R1/normal] Produto de três primos: 30 = 2 x 3 x 5
    r = largest_prime_factor(30)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Composto par pequeno: 12 = 2^2 x 3
    r = largest_prime_factor(12)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c9_r1():
    # [R1/normal] Maior primo fator aparece no meio dos fatores: 21 = 3 x 7
    r = largest_prime_factor(21)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c10_r1():
    # [R1/normal] Potência de 3: 27 = 3^3
    r = largest_prime_factor(27)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c11_r1():
    # [R1/normal] Composto com primo grande: 35 = 5 x 7
    r = largest_prime_factor(35)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c12_r1():
    # [R1/normal] Produto de primos repetidos e distintos: 100 = 2^2 x 5^2
    r = largest_prime_factor(100)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c13_r1():
    # [R1/fronteira] Menor composto válido (limite inferior de n > 1 e não primo): n = 4 = 2^2
    r = largest_prime_factor(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] Logo acima do menor composto: n = 2 é primo (fora da pré-condição), usado como fronteira do domínio n > 1
    r = largest_prime_factor(2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c15_r1():
    # [R1/fronteira] Limite inferior do domínio: n = 1 (fora da pré-condição n > 1)
    r = largest_prime_factor(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Composto logo após 4: n = 6 com fatores 2 e 3 no limite pequeno
    r = largest_prime_factor(8)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] Par de números vizinhos compostos: 49 = 7^2, no limite de quadrado de primo maior
    r = largest_prime_factor(49)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c18_r1():
    # [R1/fronteira] Composto com primo grande isolado perto de um limite: 91 = 7 x 13
    r = largest_prime_factor(91)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c21_r1():
    # [R1/invalida] Entrada fora da pré-condição: número primo (a docstring exige que n não seja primo)
    r = largest_prime_factor(13)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c22_r1():
    # [R1/normal] Composto ímpar com três fatores pequenos: 45 = 3^2 x 5
    r = largest_prime_factor(45)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c23_r1():
    # [R1/normal] Composto com maior primo fator 11: 33 = 3 x 11
    r = largest_prime_factor(33)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c24_r1():
    # [R1/normal] Potência de 2 com expoente maior: 64 = 2^6
    r = largest_prime_factor(64)
    assert type(r).__name__ == 'int'
    assert r == 2
