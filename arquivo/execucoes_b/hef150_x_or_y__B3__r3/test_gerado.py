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
    # [R1/normal] n não primo (15) retorna y
    r = x_or_y(15, 8, 5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/fronteira] n = 0 não é primo, retorna y
    r = x_or_y(0, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c4_r1():
    # [R1/fronteira] n = 1 não é primo, retorna y
    r = x_or_y(1, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c5_r1():
    # [R1/fronteira] n = 2, menor primo, retorna x
    r = x_or_y(2, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c6_r1():
    # [R1/fronteira] n = 3, primo ímpar mínimo, retorna x
    r = x_or_y(3, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c7_r1():
    # [R1/fronteira] n = 4, primeiro composto par, retorna y
    r = x_or_y(4, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c8_r1():
    # [R1/fronteira] n = 5, primo logo após 4, retorna x
    r = x_or_y(5, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c9_r1():
    # [R1/normal] n = 9, quadrado de primo (composto), retorna y
    r = x_or_y(9, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c10_r1():
    # [R1/normal] n = 11, primo, retorna x
    r = x_or_y(11, 10, 20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c11_r1():
    # [R1/normal] n = 13, primo, retorna x
    r = x_or_y(13, 100, 200)
    assert type(r).__name__ == 'int'
    assert r == 100


def test_c12_r1():
    # [R1/normal] n = 21, composto (3*7), retorna y
    r = x_or_y(21, 100, 200)
    assert type(r).__name__ == 'int'
    assert r == 200


def test_c13_r1():
    # [R1/normal] n = 25, quadrado de primo, retorna y
    r = x_or_y(25, 1, 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/normal] n = 29, primo, retorna x
    r = x_or_y(29, 7, 8)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c15_r1():
    # [R1/normal] n = 49, quadrado de 7, retorna y
    r = x_or_y(49, 7, 8)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c16_r1():
    # [R1/normal] n = 37, primo, retorna x com valores de string
    r = x_or_y(37, 'sim', 'não')
    assert type(r).__name__ == 'str'
    assert r == 'sim'


def test_c17_r1():
    # [R1/normal] n = 35 (5*7), composto, retorna y com lista
    r = x_or_y(35, [1], [2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c18_r1():
    # [R1/normal] n negativo (-7) não é primo, retorna y
    r = x_or_y(-7, 34, 12)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c19_r1():
    # [R1/invalida] n com valor de ponto flutuante (7.0), entrada fora do domínio inteiro
    r = x_or_y(7.0, 34, 12)
    assert type(r).__name__ == 'int'
    assert r == 34


def test_c20_r1():
    # [R1/normal] chamada com argumentos nomeados, n primo retorna x
    r = x_or_y(n=7, x=34, y=12)
    assert type(r).__name__ == 'int'
    assert r == 34


def test_c21_r1():
    # [R1/normal] chamada com argumentos nomeados, n composto retorna y
    r = x_or_y(n=15, x=8, y=5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c22_r1():
    # [R1/normal] x e y iguais, verifica retorno de x quando primo
    r = x_or_y(7, 42, 42)
    assert type(r).__name__ == 'int'
    assert r == 42


def test_c23_r1():
    # [R1/normal] n = 17, primo, x e y com valor None
    r = x_or_y(17, None, None)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c24_r1():
    # [R1/normal] n = 27 (3^3), composto, retorna y
    r = x_or_y(27, 3, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c25_r1():
    # [R1/fronteira] n = 97, primo de dois dígitos alto, retorna x
    r = x_or_y(97, 0, -1)
    assert type(r).__name__ == 'int'
    assert r == 0
