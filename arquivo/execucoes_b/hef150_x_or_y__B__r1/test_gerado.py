"""Testes gerados pela condição B (agente) para hef150_x_or_y."""

import math

import pytest

from alvo import x_or_y


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=7 é primo, deve retornar x=34
    assert x_or_y(7, 34, 12) == 34


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: n=15 não é primo, deve retornar y=5
    assert x_or_y(15, 8, 5) == 5


def test_c3_r1():
    # [R1/fronteira] n=2 é o menor primo, deve retornar x
    assert x_or_y(2, 10, 20) == 10


def test_c4_r1():
    # [R1/fronteira] n=1 não é primo, deve retornar y
    assert x_or_y(1, 10, 20) == 20


def test_c5_r1():
    # [R1/fronteira] n=0 não é primo, deve retornar y
    assert x_or_y(0, 10, 20) == 20


def test_c6_r1():
    # [R1/fronteira] n negativo não é primo, deve retornar y
    assert x_or_y(-7, 10, 20) == 20


def test_c7_r1():
    # [R1/normal] n=3 é primo ímpar pequeno, deve retornar x
    assert x_or_y(3, 'x', 'y') == 'x'


def test_c8_r1():
    # [R1/normal] n=4 é composto par, deve retornar y
    assert x_or_y(4, 'x', 'y') == 'y'


def test_c9_r1():
    # [R1/normal] n=97 é primo, deve retornar x
    assert x_or_y(97, 1, 2) == 1


def test_c10_r1():
    # [R1/normal] n=91 (7x13) é composto, deve retornar y
    assert x_or_y(91, 1, 2) == 2


def test_c11_r1():
    # [R1/normal] x e y podem ser de tipos diferentes; o retorno é exatamente o valor recebido
    assert x_or_y(5, [1, 2], None) == [1, 2]


def test_c12_r1():
    # [R1/normal] n composto com y None retorna None
    assert x_or_y(9, 1, None) == None
