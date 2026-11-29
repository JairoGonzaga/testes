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
    # [R1/normal] n=2, menor primo, retorna x
    assert x_or_y(2, 10, 20) == 10


def test_c4_r1():
    # [R1/fronteira] n=0 não é primo, retorna y
    assert x_or_y(0, 10, 20) == 20


def test_c5_r1():
    # [R1/fronteira] n=1 não é primo, retorna y
    assert x_or_y(1, 10, 20) == 20


def test_c6_r1():
    # [R1/normal] n=3 primo ímpar pequeno retorna x
    assert x_or_y(3, 100, 200) == 100


def test_c7_r1():
    # [R1/normal] n=4 composto par retorna y
    assert x_or_y(4, 100, 200) == 200


def test_c8_r1():
    # [R1/normal] n=5 primo retorna x
    assert x_or_y(5, 1, 2) == 1


def test_c9_r1():
    # [R1/normal] n=6 composto retorna y
    assert x_or_y(6, 1, 2) == 2


def test_c10_r1():
    # [R1/normal] n=9 quadrado de primo (composto) retorna y
    assert x_or_y(9, 7, 8) == 8


def test_c11_r1():
    # [R1/normal] n=11 primo retorna x
    assert x_or_y(11, 7, 8) == 7


def test_c12_r1():
    # [R1/normal] n=13 primo retorna x
    assert x_or_y(13, 3, 4) == 3


def test_c13_r1():
    # [R1/normal] n=25 composto (5²) retorna y
    assert x_or_y(25, 3, 4) == 4


def test_c14_r1():
    # [R1/normal] n=97 primo grande retorna x
    assert x_or_y(97, 42, 43) == 42


def test_c15_r1():
    # [R1/normal] n=100 composto retorna y
    assert x_or_y(100, 42, 43) == 43


def test_c16_r1():
    # [R1/normal] n=7919 (primo grande) retorna x
    assert x_or_y(7919, 'sim', 'nao') == 'sim'


def test_c17_r1():
    # [R1/normal] n=7920 composto retorna y
    assert x_or_y(7920, 'sim', 'nao') == 'nao'


def test_c18_r1():
    # [R1/normal] x e y podem ser negativos; primo retorna x
    assert x_or_y(7, -5, 12) == -5


def test_c19_r1():
    # [R1/normal] x e y podem ser negativos; composto retorna y
    assert x_or_y(8, -5, -12) == -12


def test_c20_r1():
    # [R1/normal] n negativo não é primo, retorna y
    assert x_or_y(-7, 34, 12) == 12


def test_c21_r1():
    # [R1/normal] x=0 retornado quando n é primo
    assert x_or_y(5, 0, 9) == 0


def test_c22_r1():
    # [R1/normal] y=0 retornado quando n não é primo
    assert x_or_y(9, 5, 0) == 0


def test_c23_r1():
    # [R1/normal] x e y de tipos diferentes; primo retorna x (string)
    assert x_or_y(3, 'a', 99) == 'a'


def test_c24_r1():
    # [R1/normal] x e y são listas; composto retorna y
    assert x_or_y(10, [1, 2], [3, 4]) == [3, 4]
