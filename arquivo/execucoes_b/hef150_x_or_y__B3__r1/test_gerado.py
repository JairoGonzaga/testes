"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef150_x_or_y."""

import math

import pytest

from alvo import x_or_y


def test_c1_r1():
    # [R1/normal] n primo pequeno (7) deve retornar x
    r = x_or_y(7, 34, 12)
    assert type(r).__name__ == 'int'
    assert r == 34


def test_c2_r1():
    # [R1/normal] n composto (15) deve retornar y
    r = x_or_y(15, 8, 5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/fronteira] n=0 não é primo, deve retornar y
    r = x_or_y(0, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c4_r1():
    # [R1/fronteira] n=1 não é primo, deve retornar y
    r = x_or_y(1, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c5_r1():
    # [R1/fronteira] n=2 é o menor primo, deve retornar x
    r = x_or_y(2, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c6_r1():
    # [R1/fronteira] n=3 é primo, deve retornar x
    r = x_or_y(3, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c7_r1():
    # [R1/fronteira] n=4 é o menor composto ímpar-par após 3, deve retornar y
    r = x_or_y(4, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c8_r1():
    # [R1/fronteira] n=5 é primo, deve retornar x
    r = x_or_y(5, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c9_r1():
    # [R1/normal] n=6 composto par, deve retornar y
    r = x_or_y(6, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c10_r1():
    # [R1/normal] n=9 quadrado de primo (composto), deve retornar y
    r = x_or_y(9, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c11_r1():
    # [R1/normal] n=11 primo maior que 10, deve retornar x
    r = x_or_y(11, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c12_r1():
    # [R1/normal] n=13 primo, deve retornar x
    r = x_or_y(13, 7, 3)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c13_r1():
    # [R1/normal] n=21 composto (3*7), deve retornar y
    r = x_or_y(21, 7, 3)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/normal] n=25 quadrado de primo, deve retornar y
    r = x_or_y(25, 1, 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c15_r1():
    # [R1/normal] n=29 primo, deve retornar x
    r = x_or_y(29, 100, 200)
    assert type(r).__name__ == 'int'
    assert r == 100


def test_c16_r1():
    # [R1/normal] n=49 composto (7*7), deve retornar y
    r = x_or_y(49, 100, 200)
    assert type(r).__name__ == 'int'
    assert r == 200


def test_c17_r1():
    # [R1/normal] n=97 primo, deve retornar x
    r = x_or_y(97, 4, 8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c18_r1():
    # [R1/normal] n=100 composto, deve retornar y
    r = x_or_y(100, 4, 8)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c19_r1():
    # [R1/normal] x e y como strings: n primo retorna x
    r = x_or_y(7, 'sim', 'nao')
    assert type(r).__name__ == 'str'
    assert r == 'sim'


def test_c20_r1():
    # [R1/normal] x e y como strings: n composto retorna y
    r = x_or_y(8, 'sim', 'nao')
    assert type(r).__name__ == 'str'
    assert r == 'nao'


def test_c21_r1():
    # [R1/normal] n primo com x=0 e y negativo: retorna x
    r = x_or_y(5, 0, -1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/normal] n composto com y=0: retorna y
    r = x_or_y(12, 9, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/normal] chamada com argumentos nomeados, n primo
    r = x_or_y(n=17, x=1, y=2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c24_r1():
    # [R1/normal] chamada com argumentos nomeados, n composto
    r = x_or_y(n=18, x=1, y=2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c25_r1():
    # [R1/normal] n=8 composto logo após primo 7, deve retornar y
    r = x_or_y(8, 34, 12)
    assert type(r).__name__ == 'int'
    assert r == 12
