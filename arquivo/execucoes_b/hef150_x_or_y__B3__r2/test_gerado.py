"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef150_x_or_y."""

import math

import pytest

from alvo import x_or_y


def test_c1_r1():
    # [R1/normal] n primo pequeno (7) retorna x
    r = x_or_y(7, 34, 12)
    assert type(r).__name__ == 'int'
    assert r == 34


def test_c2_r1():
    # [R1/normal] n composto (15) retorna y
    r = x_or_y(15, 8, 5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/fronteira] n = 0 nao e primo, retorna y
    r = x_or_y(0, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c4_r1():
    # [R1/fronteira] n = 1 nao e primo, retorna y
    r = x_or_y(1, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c5_r1():
    # [R1/fronteira] n = 2, menor primo, retorna x
    r = x_or_y(2, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c6_r1():
    # [R1/fronteira] n = 3, primo impar, retorna x
    r = x_or_y(3, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c7_r1():
    # [R1/normal] n = 4, primeiro composto par, retorna y
    r = x_or_y(4, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c8_r1():
    # [R1/normal] n = 5 primo, retorna x
    r = x_or_y(5, 8, 5)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c9_r1():
    # [R1/normal] n = 6 composto, retorna y
    r = x_or_y(6, 8, 5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c10_r1():
    # [R1/normal] n = 9, quadrado de primo (composto), retorna y
    r = x_or_y(9, 8, 5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c11_r1():
    # [R1/normal] n = 11 primo, retorna x
    r = x_or_y(11, 1, 2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/normal] n = 13 primo, retorna x
    r = x_or_y(13, 1, 2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/normal] n = 25, composto de primo ao quadrado, retorna y
    r = x_or_y(25, 1, 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/normal] n = 29 primo, retorna x
    r = x_or_y(29, 7, 3)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c15_r1():
    # [R1/normal] n = 30 composto, retorna y
    r = x_or_y(30, 7, 3)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c16_r1():
    # [R1/normal] n = 97 primo, retorna x
    r = x_or_y(97, 0, 9)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] n = 100 composto, retorna y
    r = x_or_y(100, 0, 9)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c18_r1():
    # [R1/normal] x e y iguais, verifica retorno do valor correto (primo)
    r = x_or_y(7, 4, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c19_r1():
    # [R1/normal] x e y iguais, n composto
    r = x_or_y(8, 4, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c20_r1():
    # [R1/normal] x e y negativos, n primo retorna x
    r = x_or_y(7, -3, -9)
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c21_r1():
    # [R1/normal] n negativo nao e primo, retorna y
    r = x_or_y(-7, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c22_r1():
    # [R1/normal] x e y strings, n primo retorna x
    r = x_or_y(5, 'ab', 'cd')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c23_r1():
    # [R1/normal] x e y strings, n composto retorna y
    r = x_or_y(4, 'ab', 'cd')
    assert type(r).__name__ == 'str'
    assert r == 'cd'


def test_c24_r1():
    # [R1/normal] chamada com argumentos nomeados, n primo
    r = x_or_y(n=7, x=34, y=12)
    assert type(r).__name__ == 'int'
    assert r == 34


def test_c25_r1():
    # [R1/normal] chamada com argumentos nomeados, n composto
    r = x_or_y(n=15, x=8, y=5)
    assert type(r).__name__ == 'int'
    assert r == 5
