"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef008_sum_product."""

import math

import pytest

from alvo import sum_product


def test_c1_r1():
    # [R1/normal] Lista vazia: soma deve ser 0 e produto 1 (identidades)
    r = sum_product([])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com inteiros positivos
    r = sum_product([1, 2, 3, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (10, 24)


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento positivo
    r = sum_product([5])
    assert type(r).__name__ == 'tuple'
    assert r == (5, 5)


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento zero (produto deve ser 0)
    r = sum_product([0])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    r = sum_product([-3])
    assert type(r).__name__ == 'tuple'
    assert r == (-3, -3)


def test_c6_r1():
    # [R1/normal] Lista com apenas zeros
    r = sum_product([0, 0, 0])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c7_r1():
    # [R1/normal] Lista com inteiros negativos apenas
    r = sum_product([-1, -2, -3])
    assert type(r).__name__ == 'tuple'
    assert r == (-6, -6)


def test_c8_r1():
    # [R1/normal] Mistura de positivos e negativos (produto com número par de negativos)
    r = sum_product([-2, 3, -4])
    assert type(r).__name__ == 'tuple'
    assert r == (-3, 24)


def test_c9_r1():
    # [R1/normal] Mistura de positivos e negativos (produto com número ímpar de negativos)
    r = sum_product([-2, 3, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (5, -24)


def test_c10_r1():
    # [R1/fronteira] Zero no meio da lista: soma não nula, produto zero
    r = sum_product([2, 0, 5])
    assert type(r).__name__ == 'tuple'
    assert r == (7, 0)


def test_c11_r1():
    # [R1/fronteira] Soma resultando exatamente em zero com elementos não nulos
    r = sum_product([3, -3])
    assert type(r).__name__ == 'tuple'
    assert r == (0, -9)


def test_c12_r1():
    # [R1/fronteira] Produto resultando em 1 com elementos diferentes de 1
    r = sum_product([-1, -1])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, 1)


def test_c13_r1():
    # [R1/fronteira] Par de elementos iguais a 1 (identidade multiplicativa)
    r = sum_product([1, 1])
    assert type(r).__name__ == 'tuple'
    assert r == (2, 1)


def test_c14_r1():
    # [R1/normal] Lista com elementos repetidos
    r = sum_product([2, 2, 2])
    assert type(r).__name__ == 'tuple'
    assert r == (6, 8)


def test_c15_r1():
    # [R1/normal] Lista com dois elementos positivos
    r = sum_product([7, 3])
    assert type(r).__name__ == 'tuple'
    assert r == (10, 21)


def test_c16_r1():
    # [R1/normal] Lista com dois elementos negativos (produto positivo)
    r = sum_product([-7, -3])
    assert type(r).__name__ == 'tuple'
    assert r == (-10, 21)


def test_c17_r1():
    # [R1/normal] Lista com 1 seguido de outros valores (1 é neutro na multiplicação)
    r = sum_product([1, 4, 6])
    assert type(r).__name__ == 'tuple'
    assert r == (11, 24)


def test_c18_r1():
    # [R1/normal] Lista com valores crescentes pequenos
    r = sum_product([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'tuple'
    assert r == (15, 120)


def test_c19_r1():
    # [R1/normal] Lista com zero no início e negativo no fim
    r = sum_product([0, 9, -2])
    assert type(r).__name__ == 'tuple'
    assert r == (7, 0)


def test_c20_r1():
    # [R1/normal] Lista mista com um negativo e vários positivos
    r = sum_product([10, -1, 2, 3])
    assert type(r).__name__ == 'tuple'
    assert r == (14, -60)
