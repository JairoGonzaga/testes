"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef138_is_equal_to_sum_even."""

import math

import pytest

from alvo import is_equal_to_sum_even


def test_c1_r1():
    # [R1/normal] n = 8 é a menor soma de 4 pares positivos (2+2+2+2): deve ser True
    r = is_equal_to_sum_even(8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] n = 4 é menor que a soma mínima de 4 pares positivos: False
    r = is_equal_to_sum_even(4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] n = 6 abaixo do mínimo 8: False
    r = is_equal_to_sum_even(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] n = 10 é soma de 4 pares positivos (2+2+2+4): True
    r = is_equal_to_sum_even(10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] n = 12 é soma de 4 pares positivos (2+2+2+6 ou 2+2+4+4): True
    r = is_equal_to_sum_even(12)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] n = 14 é soma de 4 pares positivos (2+2+2+8): True
    r = is_equal_to_sum_even(14)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] n = 16 é soma de 4 pares positivos (4+4+4+4): True
    r = is_equal_to_sum_even(16)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] n = 20 é soma de 4 pares positivos (2+2+8+8): True
    r = is_equal_to_sum_even(20)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] n = 30 é soma de 4 pares positivos (2+2+2+24 etc.): True
    r = is_equal_to_sum_even(30)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] n = 100 par grande, soma de 4 pares positivos: True
    r = is_equal_to_sum_even(100)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] n = 0, abaixo da soma mínima: False
    r = is_equal_to_sum_even(0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] n = 2, abaixo da soma mínima: False
    r = is_equal_to_sum_even(2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] n = 7, ímpar logo a 1 do limite 8: False
    r = is_equal_to_sum_even(7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] n = 9, ímpar logo acima do limite 8: False
    r = is_equal_to_sum_even(9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] n = 11, ímpar: False (soma de 4 pares é sempre par)
    r = is_equal_to_sum_even(11)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] n = 18, par logo acima do limite: True
    r = is_equal_to_sum_even(18)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] n = 22 par, soma de 4 pares positivos: True
    r = is_equal_to_sum_even(22)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] n = 26 par, soma de 4 pares positivos: True
    r = is_equal_to_sum_even(26)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] n = 50 par, soma de 4 pares positivos: True
    r = is_equal_to_sum_even(50)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] n = 1 ímpar pequeno: False
    r = is_equal_to_sum_even(1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] n = 3 ímpar pequeno: False
    r = is_equal_to_sum_even(3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] n = 24 par, soma de 4 pares positivos: True
    r = is_equal_to_sum_even(24)
    assert type(r).__name__ == 'bool'
    assert r == True
