"""Testes gerados pela condição B (agente) para hef046_fib4."""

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
    # [R1/normal] fib4(4) deve ser fib4(3)+fib4(2)+fib4(1)+fib4(0) = 0+2+0+0 = 2
    assert fib4(4) == 2


def test_c6_r1():
    # [R1/normal] fib4(5) deve retornar 4, conforme exemplo da docstring
    assert fib4(5) == 4


def test_c7_r1():
    # [R1/normal] fib4(6) deve retornar 8, conforme exemplo da docstring
    assert fib4(6) == 8


def test_c8_r1():
    # [R1/normal] fib4(7) deve retornar 14, conforme exemplo da docstring
    assert fib4(7) == 14


def test_c9_r1():
    # [R1/normal] fib4(8) deve seguir a recorrência: fib4(7)+fib4(6)+fib4(5)+fib4(4) = 14+8+4+2 = 28
    assert fib4(8) == 28


def test_c10_r1():
    # [R1/normal] fib4(10) deve seguir a recorrência a partir dos valores anteriores (fib4(9)=52, fib4(10)=94)
    assert fib4(10) == 94


def test_c11_r1():
    # [R1/normal] fib4(20) verifica a recorrência para um valor maior, sem recursão
    assert fib4(20) == 39520
