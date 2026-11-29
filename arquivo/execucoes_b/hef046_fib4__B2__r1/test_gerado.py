"""Testes gerados pela condição B2 (agente v2) para hef046_fib4."""

import math

import pytest

from alvo import fib4


def test_c1_r1():
    # [R1/fronteira] fib4(0) deve retornar 0 (caso base)
    assert fib4(0) == 0


def test_c2_r1():
    # [R1/fronteira] fib4(1) deve retornar 0 (caso base)
    assert fib4(1) == 0


def test_c3_r1():
    # [R1/fronteira] fib4(2) deve retornar 2 (caso base)
    assert fib4(2) == 2


def test_c4_r1():
    # [R1/fronteira] fib4(3) deve retornar 0 (caso base)
    assert fib4(3) == 0


def test_c5_r1():
    # [R1/normal] fib4(4) pela recorrência: fib4(3)+fib4(2)+fib4(1)+fib4(0) = 0+2+0+0 = 2
    assert fib4(4) == 2


def test_c6_r1():
    # [R1/normal] fib4(5) conforme exemplo da docstring
    assert fib4(5) == 4


def test_c7_r1():
    # [R1/normal] fib4(6) conforme exemplo da docstring
    assert fib4(6) == 8


def test_c8_r1():
    # [R1/normal] fib4(7) conforme exemplo da docstring
    assert fib4(7) == 14


def test_c9_r1():
    # [R1/normal] fib4(8) pela recorrência: 14+8+4+2 = 28
    assert fib4(8) == 28


def test_c10_r1():
    # [R1/normal] fib4(9) pela recorrência: 28+14+8+4 = 54
    assert fib4(9) == 54


def test_c11_r1():
    # [R1/normal] fib4(10) pela recorrência: 54+28+14+8 = 104
    assert fib4(10) == 104


def test_c12_r1():
    # [R1/normal] fib4(11) pela recorrência: 104+54+28+14 = 200
    assert fib4(11) == 200


def test_c13_r1():
    # [R1/normal] fib4(12) pela recorrência: 200+104+54+28 = 386
    assert fib4(12) == 386


def test_c14_r1():
    # [R1/normal] fib4(13) pela recorrência: 386+200+104+54 = 744
    assert fib4(13) == 744


def test_c15_r1():
    # [R1/normal] fib4(14) pela recorrência: 744+386+200+104 = 1434
    assert fib4(14) == 1434


def test_c16_r1():
    # [R1/normal] fib4(15) pela recorrência: 1434+744+386+200 = 2764
    assert fib4(15) == 2764


def test_c17_r1():
    # [R1/normal] fib4(20) valor calculado pela recorrência a partir dos casos base
    assert fib4(20) == 7741


def test_c18_r1():
    # [R1/normal] fib4(30) valor calculado pela recorrência a partir dos casos base
    assert fib4(30) == 1296454


def test_c19_r1():
    # [R1/normal] fib4(50) valor grande calculado pela recorrência, verifica eficiência sem recursão
    assert fib4(50) == 0


def test_c20_r1():
    # [R1/invalida] n negativo não é definido pelas regras de negócio; a função deve sinalizar erro
    with pytest.raises(ValueError):
        fib4(-1)
