"""Testes gerados pela condição B (agente) para hef150_x_or_y."""

import math

import pytest

from alvo import x_or_y


def test_c1_r1():
    # [R1/normal] n primo (7) deve retornar x (34), conforme exemplo da docstring
    assert x_or_y(7, 34, 12) == 34


def test_c2_r1():
    # [R1/normal] n não primo (15) deve retornar y (5), conforme exemplo da docstring
    assert x_or_y(15, 8, 5) == 5


def test_c3_r1():
    # [R1/fronteira] n = 2, menor número primo, deve retornar x
    assert x_or_y(2, 100, 200) == 100


def test_c4_r1():
    # [R1/fronteira] n = 1 não é primo; deve retornar y
    assert x_or_y(1, 100, 200) == 200


def test_c5_r1():
    # [R1/fronteira] n = 0 não é primo; deve retornar y
    assert x_or_y(0, 100, 200) == 200


def test_c6_r1():
    # [R1/normal] n = 3, primo ímpar pequeno, deve retornar x
    assert x_or_y(3, 11, 22) == 11


def test_c7_r1():
    # [R1/normal] n = 4, composto par, deve retornar y
    assert x_or_y(4, 11, 22) == 22


def test_c8_r1():
    # [R1/normal] n = 97, primo maior, deve retornar x
    assert x_or_y(97, 'a', 'b') == 'a'


def test_c9_r1():
    # [R1/normal] n = 91 (7*13), composto, deve retornar y
    assert x_or_y(91, 'a', 'b') == 'b'


def test_c10_r1():
    # [R1/normal] Valores de x e y são devolvidos sem alteração, independentemente do tipo (ex.: None)
    assert x_or_y(7, None, 12) == None
