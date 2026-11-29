"""Testes gerados pela condição B2 (agente v2) para hef102_choose_num."""

import math

import pytest

from alvo import choose_num


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior par no intervalo [12, 15] é 14
    assert choose_num(12, 15) == 14


def test_c2_r1():
    # [R1/normal] x > y, intervalo invertido sem nenhum par possível: retorna -1 (exemplo da docstring)
    assert choose_num(13, 12) == -1


def test_c3_r1():
    # [R1/normal] Intervalo [2, 8]: maior par é 8
    assert choose_num(2, 8) == 8


def test_c4_r1():
    # [R1/normal] Intervalo [3, 9]: maior par é 8
    assert choose_num(3, 9) == 8


def test_c5_r1():
    # [R1/normal] Intervalo [10, 11]: maior par é 10 (y ímpar)
    assert choose_num(10, 11) == 10


def test_c6_r1():
    # [R1/normal] Intervalo [7, 11]: maior par é 10
    assert choose_num(7, 11) == 10


def test_c7_r1():
    # [R1/normal] Intervalo [1, 100]: maior par é 100
    assert choose_num(1, 100) == 100


def test_c8_r1():
    # [R1/normal] Intervalo [1, 99]: maior par é 98
    assert choose_num(1, 99) == 98


def test_c9_r1():
    # [R1/normal] Intervalo com x = y par: retorna o próprio valor
    assert choose_num(6, 6) == 6


def test_c10_r1():
    # [R1/normal] Intervalo com x = y ímpar: não há par, retorna -1
    assert choose_num(7, 7) == -1


def test_c11_r1():
    # [R1/normal] Intervalo [5, 5] ímpar sem par: retorna -1
    assert choose_num(5, 5) == -1


def test_c12_r1():
    # [R1/normal] Intervalo [13, 13] ímpar: retorna -1
    assert choose_num(13, 13) == -1


def test_c13_r1():
    # [R1/normal] Intervalo [13, 14]: maior par é 14 (y par)
    assert choose_num(13, 14) == 14


def test_c14_r1():
    # [R1/normal] Intervalo [13, 15]: único par é 14
    assert choose_num(13, 15) == 14


def test_c15_r1():
    # [R1/normal] Intervalo [15, 15] ímpar sem par: retorna -1
    assert choose_num(15, 15) == -1


def test_c16_r1():
    # [R1/normal] Intervalo [1, 1] ímpar: retorna -1
    assert choose_num(1, 1) == -1


def test_c17_r1():
    # [R1/normal] Intervalo [2, 2] par: retorna 2
    assert choose_num(2, 2) == 2


def test_c18_r1():
    # [R1/normal] Intervalo [9, 10]: maior par é 10
    assert choose_num(9, 10) == 10


def test_c19_r1():
    # [R1/normal] Intervalo grande [1000, 1005]: maior par é 1004
    assert choose_num(1000, 1005) == 1004


def test_c20_r1():
    # [R1/normal] Intervalo invertido com x > y, mesmo que contivesse pares: retorna -1 (exemplo 2 da docstring com outros valores)
    assert choose_num(20, 10) == -1


def test_c21_r1():
    # [R1/fronteira] Limite inferior: x = 2 (menor par positivo), intervalo [2, 3] retorna 2
    assert choose_num(2, 3) == 2


def test_c22_r1():
    # [R1/fronteira] Limite superior inclusivo: y é par e pertence ao intervalo, retorna y
    assert choose_num(4, 12) == 12
