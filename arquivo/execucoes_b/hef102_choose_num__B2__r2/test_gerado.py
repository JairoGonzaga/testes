"""Testes gerados pela condição B2 (agente v2) para hef102_choose_num."""

import math

import pytest

from alvo import choose_num


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior par no intervalo [12, 15] é 14
    assert choose_num(12, 15) == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: x > y sem intervalo válido retorna -1
    assert choose_num(13, 12) == -1


def test_c3_r1():
    # [R1/normal] Intervalo [1, 10]: maior par é 10
    assert choose_num(1, 10) == 10


def test_c4_r1():
    # [R1/normal] Intervalo [3, 7]: maior par é 6
    assert choose_num(3, 7) == 6


def test_c5_r1():
    # [R1/normal] Intervalo [5, 9]: maior par é 8
    assert choose_num(5, 9) == 8


def test_c6_r1():
    # [R1/normal] Intervalo [2, 20]: maior par é 20
    assert choose_num(2, 20) == 20


def test_c7_r1():
    # [R1/normal] Intervalo [100, 111]: maior par é 110
    assert choose_num(100, 111) == 110


def test_c8_r1():
    # [R1/normal] Intervalo [7, 8]: único par é 8
    assert choose_num(7, 8) == 8


def test_c9_r1():
    # [R1/normal] Intervalo [14, 17]: maior par é 16
    assert choose_num(14, 17) == 16


def test_c10_r1():
    # [R1/normal] Intervalo [9, 11]: único par é 10
    assert choose_num(9, 11) == 10


def test_c11_r1():
    # [R1/normal] Intervalo de dois ímpares consecutivos [5, 6] com par no limite superior
    assert choose_num(5, 6) == 6


def test_c12_r1():
    # [R1/normal] Intervalo sem par: [7, 7] (único ímpar) retorna -1
    assert choose_num(7, 7) == -1


def test_c13_r1():
    # [R1/normal] Intervalo sem par: [13, 13] retorna -1
    assert choose_num(13, 13) == -1


def test_c14_r1():
    # [R1/normal] Intervalo sem par: [15, 15] retorna -1
    assert choose_num(15, 15) == -1


def test_c15_r1():
    # [R1/normal] Intervalo sem par: [21, 23] (apenas ímpares) retorna -1
    assert choose_num(21, 23) == -1


def test_c16_r1():
    # [R1/fronteira] Limite: x == y par retorna o próprio valor
    assert choose_num(8, 8) == 8


def test_c17_r1():
    # [R1/fronteira] Limite: x == y ímpar retorna -1
    assert choose_num(9, 9) == -1


def test_c18_r1():
    # [R1/fronteira] Limite: x == y == 1 (menor positivo, ímpar) retorna -1
    assert choose_num(1, 1) == -1


def test_c19_r1():
    # [R1/fronteira] Limite inferior inclusivo: x par e intervalo [2, 3] retorna 2
    assert choose_num(2, 3) == 2


def test_c20_r1():
    # [R1/fronteira] Limite superior inclusivo: y par e intervalo [19, 20] retorna 20
    assert choose_num(19, 20) == 20


def test_c21_r1():
    # [R1/fronteira] Limite: x par fora do intervalo quando y < x (intervalo vazio) retorna -1
    assert choose_num(12, 11) == -1


def test_c22_r1():
    # [R1/fronteira] Limite: y = x - 1 (intervalo vazio) com valores pares retorna -1
    assert choose_num(20, 19) == -1


def test_c23_r1():
    # [R1/normal] Intervalo grande [1, 1000]: maior par é 1000
    assert choose_num(1, 1000) == 1000


def test_c24_r1():
    # [R1/normal] Intervalo grande [999, 1001]: único par é 1000
    assert choose_num(999, 1001) == 1000


def test_c25_r1():
    # [R1/normal] Intervalo [4, 4] com par retorna 4
    assert choose_num(4, 4) == 4
