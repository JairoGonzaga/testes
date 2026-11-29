"""Testes gerados pela condição B2 (agente v2) para hef102_choose_num."""

import math

import pytest

from alvo import choose_num


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior par dentro de [12, 15] é 14
    assert choose_num(12, 15) == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: intervalo invertido (x > y) sem solução retorna -1
    assert choose_num(13, 12) == -1


def test_c3_r1():
    # [R1/normal] Intervalo com um único inteiro par retorna esse par
    assert choose_num(4, 4) == 4


def test_c4_r1():
    # [R1/normal] Intervalo com um único inteiro ímpar não tem par: retorna -1
    assert choose_num(5, 5) == -1


def test_c5_r1():
    # [R1/normal] Intervalo de dois inteiros consecutivos ímpar-par retorna o par
    assert choose_num(7, 8) == 8


def test_c6_r1():
    # [R1/normal] Intervalo de dois inteiros consecutivos par-ímpar retorna o par (o inicial)
    assert choose_num(8, 9) == 8


def test_c7_r1():
    # [R1/normal] Intervalo com vários pares retorna o maior par
    assert choose_num(1, 20) == 20


def test_c8_r1():
    # [R1/normal] Intervalo de ímpares apenas (nenhum par) retorna -1
    assert choose_num(3, 7) == -1


def test_c9_r1():
    # [R1/normal] Maior par é o limite superior y quando y é par
    assert choose_num(10, 16) == 16


def test_c10_r1():
    # [R1/normal] Limite superior y ímpar: retorna o par imediatamente anterior
    assert choose_num(10, 17) == 16


def test_c11_r1():
    # [R1/normal] Limite inferior x par incluído no intervalo quando é o único par
    assert choose_num(6, 7) == 6


def test_c12_r1():
    # [R1/normal] Intervalo grande com y ímpar retorna o maior par
    assert choose_num(100, 201) == 200


def test_c13_r1():
    # [R1/normal] Intervalo grande com y par retorna y
    assert choose_num(100, 200) == 200


def test_c14_r1():
    # [R1/normal] Intervalo x=1, y=2 retorna 2
    assert choose_num(1, 2) == 2


def test_c15_r1():
    # [R1/normal] Intervalo x=1, y=1 (ímpar) retorna -1
    assert choose_num(1, 1) == -1


def test_c16_r1():
    # [R1/normal] Intervalo com x > y que contém pares ainda retorna -1
    assert choose_num(20, 10) == -1


def test_c17_r1():
    # [R1/normal] Intervalo x=2, y=3 retorna 2
    assert choose_num(2, 3) == 2


def test_c18_r1():
    # [R1/normal] Intervalo x=9, y=10 retorna 10
    assert choose_num(9, 10) == 10


def test_c19_r1():
    # [R1/fronteira] Limite x = y ímpar sem par: -1 (fronteira inferior/superior coincidentes)
    assert choose_num(11, 11) == -1


def test_c20_r1():
    # [R1/fronteira] Limite x = y par: retorna x (fronteira inclusiva)
    assert choose_num(12, 12) == 12


def test_c21_r1():
    # [R1/fronteira] Logo acima do limite y: y+1 ímpar, y par é o maior par retornado
    assert choose_num(3, 4) == 4


def test_c22_r1():
    # [R1/fronteira] Logo abaixo do limite x: x-1 é par mas está fora do intervalo, resultado -1 quando só ele existe
    assert choose_num(5, 5) == -1
