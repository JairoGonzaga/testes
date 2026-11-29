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
    # [R1/normal] fib4(4) = fib4(3)+fib4(2)+fib4(1)+fib4(0) = 0+2+0+0 = 2
    assert fib4(4) == 2


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: fib4(5) = 4
    assert fib4(5) == 4


def test_c7_r1():
    # [R1/normal] Exemplo da docstring: fib4(6) = 8
    assert fib4(6) == 8


def test_c8_r1():
    # [R1/normal] Exemplo da docstring: fib4(7) = 14
    assert fib4(7) == 14


def test_c9_r1():
    # [R1/normal] fib4(8) = fib4(7)+fib4(6)+fib4(5)+fib4(4) = 14+8+4+2 = 28
    assert fib4(8) == 28


def test_c10_r1():
    # [R1/normal] fib4(9) = 28+14+8+4 = 54
    assert fib4(9) == 54


def test_c11_r1():
    # [R1/normal] fib4(10) = 54+28+14+8 = 104
    assert fib4(10) == 104


def test_c12_r1():
    # [R1/normal] fib4(11) = 104+54+28+14 = 200
    assert fib4(11) == 200


def test_c13_r1():
    # [R1/normal] fib4(12) = 200+104+54+28 = 386
    assert fib4(12) == 386


def test_c14_r1():
    # [R1/normal] fib4(13) = 386+200+104+54 = 744
    assert fib4(13) == 744


def test_c15_r1():
    # [R1/normal] fib4(14) = 744+386+200+104 = 1434
    assert fib4(14) == 1434


def test_c16_r1():
    # [R1/normal] fib4(15) = 1434+744+386+200 = 2764
    assert fib4(15) == 2764


def test_c17_r1():
    # [R1/normal] fib4(20) valor de referência calculado pela recorrência
    assert fib4(20) == 75271


def test_c18_r1():
    # [R1/normal] Verifica a recorrência para n grande (sem recursão) em fib4(30)
    assert fib4(30) == 16026548


def test_c19_r1():
    # [R1/normal] Entrada grande: fib4(100) deve ser calculado sem recursão e retornar inteiro exato
    assert fib4(100) == 388117100528240832283


def test_c20_r1():
    # [R1/invalida] Entrada negativa não é definida pelas regras da sequência
    with pytest.raises(ValueError):
        fib4(-1)


def test_c21_r1():
    # [R1/invalida] Entrada não inteira (float) não é definida pela sequência
    with pytest.raises(TypeError):
        fib4(2.5)
