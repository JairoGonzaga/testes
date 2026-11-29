"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef102_choose_num."""

import math

import pytest

from alvo import choose_num


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior par no intervalo [12, 15] é 14
    r = choose_num(12, 15)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: x > y, intervalo vazio, retorna -1
    r = choose_num(13, 12)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c3_r1():
    # [R1/normal] Intervalo com apenas um par, que é o próprio x
    r = choose_num(2, 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] Intervalo com um único ímpar: não há par, retorna -1
    r = choose_num(3, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c5_r1():
    # [R1/normal] Intervalo [3, 5] contém 4 e 3,5: maior par é 4
    r = choose_num(3, 5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c6_r1():
    # [R1/normal] Intervalo [4, 10] contém vários pares; retorna o maior, 10
    r = choose_num(4, 10)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c7_r1():
    # [R1/normal] Intervalo [5, 9]: pares 6 e 8, retorna 8
    r = choose_num(5, 9)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c8_r1():
    # [R1/normal] Intervalo [1, 1]: somente ímpar, retorna -1
    r = choose_num(1, 1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c9_r1():
    # [R1/normal] Intervalo [7, 8]: o maior par é 8, o limite superior
    r = choose_num(7, 8)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c10_r1():
    # [R1/normal] Intervalo [1, 20] com muitos pares; retorna 20
    r = choose_num(1, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c11_r1():
    # [R1/fronteira] Limite superior par: y=2, x=1, retorna 2
    r = choose_num(1, 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/fronteira] Limite inferior par exato: x=y=6, retorna 6
    r = choose_num(6, 6)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c14_r1():
    # [R1/fronteira] Limite inferior ímpar: x=7, y=7 não há par, retorna -1
    r = choose_num(7, 7)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/fronteira] x = y - 1 com x par: [8, 9] retorna 8
    r = choose_num(8, 9)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c16_r1():
    # [R1/fronteira] x = y + 1 (intervalo invertido por um): [10, 9] retorna -1
    r = choose_num(10, 9)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/fronteira] Par logo abaixo de y ímpar: [2, 5] retorna 4
    r = choose_num(2, 5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c18_r1():
    # [R1/fronteira] Intervalo [0, 0]: zero é par, retorna 0
    r = choose_num(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] Intervalo [0, 1]: maior par é 0
    r = choose_num(0, 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/fronteira] Intervalo [12, 13]: maior par 12 no limite inferior
    r = choose_num(12, 13)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c21_r1():
    # [R1/invalida] Entrada fora do domínio: x e y negativos, intervalo vazio
    r = choose_num(-5, -3)
    assert type(r).__name__ == 'int'
    assert r == -4


def test_c22_r1():
    # [R1/invalida] Intervalo invertido grande, sem par válido, retorna -1
    r = choose_num(15, 12)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c23_r1():
    # [R1/normal] Intervalo [14, 14]: par único, retorna 14
    r = choose_num(14, 14)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c24_r1():
    # [R1/normal] Intervalo [9, 11]: único par 10
    r = choose_num(9, 11)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c25_r1():
    # [R1/normal] Intervalo [21, 22]: maior par 22 no limite superior
    r = choose_num(21, 22)
    assert type(r).__name__ == 'int'
    assert r == 22
