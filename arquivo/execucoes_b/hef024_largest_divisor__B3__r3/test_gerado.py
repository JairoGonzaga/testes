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
    # [R1/normal] n=12, maior divisor menor que n é 6
    r = largest_divisor(12)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c3_r1():
    # [R1/normal] n=10, maior divisor próprio é 5
    r = largest_divisor(10)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c4_r1():
    # [R1/normal] n=9, divisor próprio maior é 3
    r = largest_divisor(9)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c5_r1():
    # [R1/normal] n=100, maior divisor próprio é 50
    r = largest_divisor(100)
    assert type(r).__name__ == 'int'
    assert r == 50


def test_c6_r1():
    # [R1/normal] n=49, quadrado de primo, resultado 7
    r = largest_divisor(49)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c7_r1():
    # [R1/normal] n=7, primo, único divisor próprio é 1
    r = largest_divisor(7)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/normal] n=36, vários divisores, maior próprio é 18
    r = largest_divisor(36)
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c9_r1():
    # [R1/normal] n=21, produto de dois primos distintos
    r = largest_divisor(21)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c10_r1():
    # [R1/normal] n=30, maior divisor próprio é 15
    r = largest_divisor(30)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c11_r1():
    # [R1/fronteira] menor entrada válida n=2, único divisor próprio é 1
    r = largest_divisor(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] n=3, primo pequeno, resultado 1
    r = largest_divisor(3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] n=4, menor composto, resultado 2
    r = largest_divisor(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] n=6, resultado 3
    r = largest_divisor(6)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c15_r1():
    # [R1/fronteira] n=8, potência de 2, resultado 4
    r = largest_divisor(8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c16_r1():
    # [R1/fronteira] n=25, quadrado de primo ímpar, resultado 5
    r = largest_divisor(25)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c17_r1():
    # [R1/fronteira] n=1024, potência de 2 grande, resultado 512
    r = largest_divisor(1024)
    assert type(r).__name__ == 'int'
    assert r == 512


def test_c18_r1():
    # [R1/fronteira] n=1, limite inferior do domínio positivo, sem divisor próprio
    r = largest_divisor(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/invalida] n=0, entrada fora do domínio, sem regra definindo o resultado
    r = largest_divisor(0)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/invalida] n negativo, fora do domínio descrito
    r = largest_divisor(-10)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] n=45, dois primos distintos com potências, resultado 15
    r = largest_divisor(45)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c22_r1():
    # [R1/normal] n=50, resultado 25
    r = largest_divisor(50)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c23_r1():
    # [R1/normal] n=27, potência de primo ímpar, resultado 9
    r = largest_divisor(27)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c24_r1():
    # [R1/normal] n=77, produto de primos 7 e 11, resultado 11
    r = largest_divisor(77)
    assert type(r).__name__ == 'int'
    assert r == 11
