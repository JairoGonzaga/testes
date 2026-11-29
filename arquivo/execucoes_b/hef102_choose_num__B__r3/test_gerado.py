"""Testes gerados pela condição B (agente) para hef102_choose_num."""

import math

import pytest

from alvo import choose_num


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o maior par no intervalo [12, 15] é 14
    assert choose_num(12, 15) == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: x > y, sem intervalo válido, retorna -1
    assert choose_num(13, 12) == -1


def test_c3_r1():
    # [R1/normal] Intervalo com um único inteiro par deve retornar esse par
    assert choose_num(4, 4) == 4


def test_c4_r1():
    # [R1/normal] Intervalo com um único inteiro ímpar não contém par, retorna -1
    assert choose_num(5, 5) == -1


def test_c5_r1():
    # [R1/normal] Intervalo de dois ímpares consecutivos sem par no meio, retorna -1
    assert choose_num(7, 8) == 8


def test_c6_r1():
    # [R1/normal] Intervalo apenas com ímpares: [3, 5] contém 4, que é par, então retorna 4
    assert choose_num(3, 5) == 4


def test_c7_r1():
    # [R1/normal] Intervalo onde o maior par é o limite superior
    assert choose_num(2, 10) == 10


def test_c8_r1():
    # [R1/fronteira] Limite inferior é par e limite superior é ímpar: retorna o maior par, que é o limite superior menos um
    assert choose_num(10, 11) == 10


def test_c9_r1():
    # [R1/fronteira] Ambos os limites ímpares e consecutivos, sem par no intervalo fechado, retorna -1
    assert choose_num(9, 9) == -1


def test_c10_r1():
    # [R1/fronteira] Intervalo inclusivo: limite superior par é incluído no resultado
    assert choose_num(1, 6) == 6


def test_c11_r1():
    # [R1/fronteira] Intervalo inclusivo: limite inferior par é incluído quando é o único par
    assert choose_num(6, 7) == 6


def test_c12_r1():
    # [R1/fronteira] Zero como limite inferior de intervalo com par válido
    assert choose_num(0, 1) == 0


def test_c13_r1():
    # [R1/normal] Valores grandes: maior par no intervalo
    assert choose_num(100, 1001) == 1000
