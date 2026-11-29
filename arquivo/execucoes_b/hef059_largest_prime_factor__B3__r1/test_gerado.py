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
    # [R1/normal] Potência de 3: 27 = 3^3
    r = largest_prime_factor(27)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Produto de três primos pequenos: 30 = 2 x 3 x 5
    r = largest_prime_factor(30)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c7_r1():
    # [R1/normal] Fator primo maior que a raiz: 14 = 2 x 7
    r = largest_prime_factor(14)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c8_r1():
    # [R1/normal] Fator primo grande com um pequeno: 35 = 5 x 7
    r = largest_prime_factor(35)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c9_r1():
    # [R1/normal] Composto com fator primo repetido e maior no fim: 12 = 2^2 x 3
    r = largest_prime_factor(12)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c10_r1():
    # [R1/normal] Potência de 5: 125 = 5^3
    r = largest_prime_factor(125)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c11_r1():
    # [R1/normal] Número com primo grande isolado: 91 = 7 x 13
    r = largest_prime_factor(91)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c12_r1():
    # [R1/normal] Produto de primos com potências: 360 = 2^3 x 3^2 x 5
    r = largest_prime_factor(360)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c13_r1():
    # [R1/fronteira] Menor composto válido logo acima de 1: 4 = 2^2
    r = largest_prime_factor(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] Menor composto ímpar: 9, limite do caso ímpar mínimo
    r = largest_prime_factor(15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c15_r1():
    # [R1/fronteira] Entrada n = 2, primo, fora da premissa de n não ser primo (limite inferior do domínio testado)
    r = largest_prime_factor(2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/fronteira] Entrada n = 3, primo, fronteira do lado oposto ao composto 4
    r = largest_prime_factor(3)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c17_r1():
    # [R1/fronteira] Par de primos consecutivos produto: 10 = 2 x 5, fronteira entre fator menor e maior
    r = largest_prime_factor(10)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c18_r1():
    # [R1/fronteira] Número com primo maior exatamente igual ao quadrado do menor: 49 = 7^2
    r = largest_prime_factor(49)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c19_r1():
    # [R1/fronteira] Composto logo acima de um primo: 26 = 2 x 13
    r = largest_prime_factor(26)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c20_r1():
    # [R1/fronteira] Composto de dois primos próximos: 77 = 7 x 11
    r = largest_prime_factor(77)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c21_r1():
    # [R1/fronteira] Composto com único fator primo maior que 2, ímpar: 25 = 5^2
    r = largest_prime_factor(25)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c22_r1():
    # [R1/invalida] n = 1, violando a premissa n > 1 da regra R1
    r = largest_prime_factor(1)
    assert type(r).__name__ == 'NoneType'
    assert r == None
