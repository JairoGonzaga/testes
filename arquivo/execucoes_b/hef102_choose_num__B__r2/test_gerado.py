"""Testes gerados pela condição B (agente) para hef102_choose_num."""

import math

import pytest

from alvo import choose_num


def test_c1_r1():
    # [R1/normal] Intervalo com um único par par no meio; retorna o maior par dentro de [x, y] (exemplo da docstring)
    assert choose_num(12, 15) == 14


def test_c2_r1():
    # [R1/invalida] x maior que y: intervalo vazio, sem inteiro par; retorna -1 (exemplo da docstring)
    assert choose_num(13, 12) == -1


def test_c3_r1():
    # [R1/normal] Intervalo com um único inteiro, que é par; retorna esse próprio valor
    assert choose_num(4, 4) == 4


def test_c4_r1():
    # [R1/normal] Intervalo com um único inteiro, que é ímpar; não há par, retorna -1
    assert choose_num(5, 5) == -1


def test_c5_r1():
    # [R1/fronteira] Extremo superior y é par e está incluído no intervalo; deve ser retornado
    assert choose_num(3, 8) == 8


def test_c6_r1():
    # [R1/fronteira] Extremo inferior x é par e está incluído; intervalo [4,5] contém apenas o par 4
    assert choose_num(4, 5) == 4


def test_c7_r1():
    # [R1/fronteira] Intervalo [7,9] contém apenas o ímpar 7, 8 (par) e 9; deve retornar 8, o maior par
    assert choose_num(7, 9) == 8


def test_c8_r1():
    # [R1/normal] Intervalo com apenas números ímpares consecutivos (sem par no meio): [7,7] não tem par, retorna -1
    assert choose_num(7, 7) == -1


def test_c9_r1():
    # [R1/normal] Intervalo grande; deve retornar o maior par dentro de [1, 100], que é 100
    assert choose_num(1, 100) == 100


def test_c10_r1():
    # [R1/normal] Intervalo com ímpar no limite superior; o maior par dentro de [10, 15] é 14
    assert choose_num(10, 15) == 14
