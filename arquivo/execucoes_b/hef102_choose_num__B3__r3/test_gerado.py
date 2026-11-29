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
    # [R1/normal] Exemplo da docstring: intervalo invertido (x > y) sem valores válidos retorna -1
    r = choose_num(13, 12)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c3_r1():
    # [R1/normal] Intervalo com um único par [2, 2] retorna 2
    r = choose_num(2, 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] Intervalo com um único ímpar [3, 3] não tem par, retorna -1
    r = choose_num(3, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c5_r1():
    # [R1/normal] Intervalo [3, 5] contém 4 e 5; o maior par é 4
    r = choose_num(3, 5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c6_r1():
    # [R1/normal] Intervalo [5, 7] contém apenas 5, 6, 7; o maior par é 6
    r = choose_num(5, 7)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c7_r1():
    # [R1/normal] Intervalo [1, 10] com vários pares; o maior par é 10
    r = choose_num(1, 10)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c8_r1():
    # [R1/normal] Intervalo [1, 9]; o maior par é 8, pois 9 é ímpar
    r = choose_num(1, 9)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c9_r1():
    # [R1/normal] Intervalo [7, 8]; o maior par é 8, extremo superior incluído
    r = choose_num(7, 8)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c10_r1():
    # [R1/normal] Intervalo [6, 7]; o maior par é 6, extremo inferior incluído
    r = choose_num(6, 7)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c11_r1():
    # [R1/normal] Intervalo [1, 1] sem pares retorna -1
    r = choose_num(1, 1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c12_r1():
    # [R1/normal] Intervalo [9, 11] apenas ímpares 9 e 11 e par 10; resultado 10
    r = choose_num(9, 11)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c13_r1():
    # [R1/normal] Intervalo [4, 4] com par único, retorna 4
    r = choose_num(4, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c14_r1():
    # [R1/normal] Intervalo invertido [10, 2] retorna -1 mesmo havendo pares em outra ordem
    r = choose_num(10, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/fronteira] Limite inferior: x = 0 com y = 0 retorna 0 (zero é par e está no intervalo)
    r = choose_num(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Limite inferior: x = 0, y = 1; o maior par no intervalo é 0
    r = choose_num(0, 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Intervalo [0, 3] com x no limite inferior; o maior par é 2
    r = choose_num(0, 3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Limite de inversão: x = y + 1 com y par (x = 3, y = 2); intervalo vazio, retorna -1
    r = choose_num(3, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c19_r1():
    # [R1/fronteira] Intervalo [14, 14] com par no limite, retorna 14
    r = choose_num(14, 14)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c20_r1():
    # [R1/fronteira] Intervalo [15, 15] com ímpar no limite, retorna -1
    r = choose_num(15, 15)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/fronteira] Intervalo [2, 3]: o maior par é 2, extremo superior ímpar excluído do resultado
    r = choose_num(2, 3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c22_r1():
    # [R1/invalida] Entrada não positiva: x negativo; regras só definem números positivos, sem comportamento especificado
    r = choose_num(-4, 2)
    assert type(r).__name__ == 'int'
    assert r == 2
