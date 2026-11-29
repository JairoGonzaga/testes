"""Testes gerados pela condição B2 (agente v2) para hef150_x_or_y."""

import math

import pytest

from alvo import x_or_y


def test_c1_r1():
    # [R1/normal] n primo (7) retorna x
    assert x_or_y(7, 34, 12) == 34


def test_c2_r1():
    # [R1/normal] n não primo (15) retorna y
    assert x_or_y(15, 8, 5) == 5


def test_c3_r1():
    # [R1/normal] n=2 (menor primo) retorna x
    assert x_or_y(2, 10, 20) == 10


def test_c4_r1():
    # [R1/fronteira] n=3 primo ímpar pequeno retorna x
    assert x_or_y(3, 'a', 'b') == 'a'


def test_c5_r1():
    # [R1/fronteira] n=1 não é primo, retorna y
    assert x_or_y(1, 10, 20) == 20


def test_c6_r1():
    # [R1/fronteira] n=0 não é primo, retorna y
    assert x_or_y(0, 10, 20) == 20


def test_c7_r1():
    # [R1/fronteira] n=-7 negativo não é primo, retorna y
    assert x_or_y(-7, 10, 20) == 20


def test_c8_r1():
    # [R1/normal] n=4 composto par retorna y
    assert x_or_y(4, 1, 9) == 9


def test_c9_r1():
    # [R1/normal] n=9 quadrado de primo (composto) retorna y
    assert x_or_y(9, 1, 9) == 9


def test_c10_r1():
    # [R1/normal] n=13 primo retorna x
    assert x_or_y(13, 100, 200) == 100


def test_c11_r1():
    # [R1/normal] n=97 primo grande retorna x
    assert x_or_y(97, 5, 6) == 5


def test_c12_r1():
    # [R1/normal] n=100 composto retorna y
    assert x_or_y(100, 5, 6) == 6


def test_c13_r1():
    # [R1/normal] n=21 composto (3*7) retorna y
    assert x_or_y(21, 34, 12) == 12


def test_c14_r1():
    # [R1/normal] n=11 primo retorna x (valores de x/y são strings)
    assert x_or_y(11, 'sim', 'não') == 'sim'


def test_c15_r1():
    # [R1/normal] n=25 composto (5*5) retorna y
    assert x_or_y(25, 'sim', 'não') == 'não'


def test_c16_r1():
    # [R1/normal] n=49 composto (7*7) retorna y
    assert x_or_y(49, 0, -1) == -1


def test_c17_r1():
    # [R1/normal] retorno de x é o próprio valor, não alterado (x=None, n primo)
    assert x_or_y(5, None, 2) == None


def test_c18_r1():
    # [R1/normal] retorno de y é o próprio valor, não alterado (y=None, n composto)
    assert x_or_y(6, 2, None) == None


def test_c19_r1():
    # [R1/normal] n primo com x=0 retorna 0 (falsy preservado)
    assert x_or_y(5, 0, 7) == 0


def test_c20_r1():
    # [R1/normal] n composto com y=0 retorna 0 (falsy preservado)
    assert x_or_y(8, 7, 0) == 0


def test_c21_r1():
    # [R1/normal] n=31 primo retorna x
    assert x_or_y(31, 3, 4) == 3


def test_c22_r1():
    # [R1/normal] n=1000 composto retorna y
    assert x_or_y(1000, 3, 4) == 4
