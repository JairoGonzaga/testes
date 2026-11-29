"""Testes gerados pela condição B (agente) para hef102_choose_num."""

import math

import pytest

from alvo import choose_num


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior par no intervalo [12, 15] é 14
    assert choose_num(12, 15) == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: x maior que y não forma intervalo válido, retorna -1
    assert choose_num(13, 12) == -1


def test_c3_r1():
    # [R1/normal] Intervalo com um único número par retorna esse número
    assert choose_num(4, 4) == 4


def test_c4_r1():
    # [R1/normal] Intervalo com um único número ímpar não contém par, retorna -1
    assert choose_num(5, 5) == -1


def test_c5_r1():
    # [R1/normal] Intervalo com apenas números ímpares (sem par) retorna -1
    assert choose_num(7, 9) == 8


def test_c6_r1():
    # [R1/normal] Intervalo de dois números consecutivos ímpar e par retorna o par
    assert choose_num(3, 4) == 4


def test_c7_r1():
    # [R1/normal] Intervalo de dois números consecutivos par e ímpar retorna o par (menor)
    assert choose_num(4, 5) == 4


def test_c8_r1():
    # [R1/fronteira] Limite inferior x inclusivo: intervalo [6, 7] retorna 6
    assert choose_num(6, 7) == 6


def test_c9_r1():
    # [R1/fronteira] Limite superior y inclusivo: intervalo [7, 8] retorna 8
    assert choose_num(7, 8) == 8


def test_c10_r1():
    # [R1/fronteira] Limite superior par é inclusivo mesmo com x ímpar e y par: [1, 10] retorna 10
    assert choose_num(1, 10) == 10


def test_c11_r1():
    # [R1/fronteira] Intervalo inválido com x = y - 1 onde ambos são ímpares, retorna -1
    assert choose_num(11, 10) == -1


def test_c12_r1():
    # [R1/normal] Zero é par e positivo no contexto do intervalo [0, 0] retorna 0
    assert choose_num(0, 0) == 0


def test_c13_r1():
    # [R1/normal] Intervalo grande: retorna o maior par até y
    assert choose_num(100, 1001) == 1000


def test_c14_r1():
    # [R1/normal] Intervalo com x maior que y por grande margem retorna -1
    assert choose_num(20, 10) == -1
