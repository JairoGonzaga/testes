"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef046_fib4."""

import math

import pytest

from alvo import fib4


def test_c1_r1():
    # [R1/normal] caso base fib4(0) = 0
    r = fib4(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] caso base fib4(1) = 0
    r = fib4(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] caso base fib4(2) = 2
    r = fib4(2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] caso base fib4(3) = 0
    r = fib4(3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] primeiro valor da recorrência com n=4 (soma dos quatro anteriores)
    r = fib4(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] exemplo da docstring fib4(5) = 4
    r = fib4(5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] exemplo da docstring fib4(6) = 8
    r = fib4(6)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c8_r1():
    # [R1/normal] exemplo da docstring fib4(7) = 14
    r = fib4(7)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c9_r1():
    # [R1/normal] valor pequeno intermediário da recorrência, n=8
    r = fib4(8)
    assert type(r).__name__ == 'int'
    assert r == 28


def test_c10_r1():
    # [R1/normal] valor pequeno intermediário da recorrência, n=9
    r = fib4(9)
    assert type(r).__name__ == 'int'
    assert r == 54


def test_c11_r1():
    # [R1/normal] valor pequeno intermediário da recorrência, n=10
    r = fib4(10)
    assert type(r).__name__ == 'int'
    assert r == 104


def test_c12_r1():
    # [R1/normal] valor pequeno intermediário da recorrência, n=12
    r = fib4(12)
    assert type(r).__name__ == 'int'
    assert r == 386


def test_c13_r1():
    # [R1/normal] valor pequeno intermediário da recorrência, n=15
    r = fib4(15)
    assert type(r).__name__ == 'int'
    assert r == 2764


def test_c16_r1():
    # [R1/normal] entrada maior para verificar que a sequência cresce, n=20
    r = fib4(20)
    assert type(r).__name__ == 'int'
    assert r == 73552


def test_c17_r1():
    # [R1/normal] entrada moderada, n=30
    r = fib4(30)
    assert type(r).__name__ == 'int'
    assert r == 52080824


def test_c18_r1():
    # [R1/normal] entrada moderada, n=25
    r = fib4(25)
    assert type(r).__name__ == 'int'
    assert r == 1957204


def test_c19_r1():
    # [R1/normal] entrada com argumento passado como keyword
    r = fib4(n=7)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c20_r1():
    # [R1/invalida] índice negativo está fora do domínio das regras, que só definem n >= 0
    r = fib4(-1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/invalida] índice negativo maior em módulo, fora do domínio das regras
    r = fib4(-5)
    assert type(r).__name__ == 'int'
    assert r == 0
