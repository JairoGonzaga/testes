"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] exemplo da docstring com número negativo: -12 tem dígitos 1 (par) e 2 (ímpar)
    r = even_odd_count(-12)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c2_r1():
    # [R1/normal] exemplo da docstring: 123 tem 1 par (2) e 2 ímpares (1, 3)
    r = even_odd_count(123)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 2)


def test_c3_r1():
    # [R1/normal] um único dígito par positivo
    r = even_odd_count(4)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c4_r1():
    # [R1/normal] um único dígito ímpar positivo
    r = even_odd_count(7)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c5_r1():
    # [R1/normal] somente dígitos pares
    r = even_odd_count(2468)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 0)


def test_c6_r1():
    # [R1/normal] somente dígitos ímpares
    r = even_odd_count(135)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 3)


def test_c7_r1():
    # [R1/normal] negativo com dígitos pares e ímpares misturados
    r = even_odd_count(-375)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 3)


def test_c8_r1():
    # [R1/normal] número com zeros, que são pares
    r = even_odd_count(1001)
    assert type(r).__name__ == 'tuple'
    assert r == (2, 2)


def test_c9_r1():
    # [R1/normal] número negativo com um único dígito par
    r = even_odd_count(-8)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c10_r1():
    # [R1/normal] número negativo com um único dígito ímpar
    r = even_odd_count(-9)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c11_r1():
    # [R1/fronteira] zero: único dígito 0, que é par
    r = even_odd_count(0)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c12_r1():
    # [R1/fronteira] menor valor de um dígito positivo (1, ímpar)
    r = even_odd_count(1)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c13_r1():
    # [R1/fronteira] fronteira superior de um dígito (9, ímpar)
    r = even_odd_count(9)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c14_r1():
    # [R1/fronteira] transição de um para dois dígitos (10)
    r = even_odd_count(10)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c15_r1():
    # [R1/fronteira] fronteira de dois dígitos (99, todos ímpares)
    r = even_odd_count(99)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 2)


def test_c16_r1():
    # [R1/fronteira] transição para três dígitos (100)
    r = even_odd_count(100)
    assert type(r).__name__ == 'tuple'
    assert r == (2, 1)


def test_c17_r1():
    # [R1/fronteira] negativo no limite de um dígito (-1, ímpar)
    r = even_odd_count(-1)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c19_r1():
    # [R1/normal] número grande com dígitos variados
    r = even_odd_count(9876543210)
    assert type(r).__name__ == 'tuple'
    assert r == (5, 5)


def test_c20_r1():
    # [R1/normal] número grande negativo com dígitos repetidos
    r = even_odd_count(-222333)
    assert type(r).__name__ == 'tuple'
    assert r == (3, 3)
