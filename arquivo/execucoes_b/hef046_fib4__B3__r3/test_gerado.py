"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef046_fib4."""

import math

import pytest

from alvo import fib4


def test_c1_r1():
    # [R1/normal] caso base fib4(0) retorna 0
    r = fib4(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] caso base fib4(1) retorna 0
    r = fib4(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] caso base fib4(2) retorna 2
    r = fib4(2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] caso base fib4(3) retorna 0
    r = fib4(3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] primeiro valor pela recorrência, fib4(4) = soma dos 4 anteriores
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
    # [R1/normal] valor pequeno adicional fib4(8) pela recorrência
    r = fib4(8)
    assert type(r).__name__ == 'int'
    assert r == 28


def test_c10_r1():
    # [R1/normal] valor pequeno adicional fib4(9) pela recorrência
    r = fib4(9)
    assert type(r).__name__ == 'int'
    assert r == 54


def test_c11_r1():
    # [R1/normal] valor moderado fib4(10) pela recorrência
    r = fib4(10)
    assert type(r).__name__ == 'int'
    assert r == 104


def test_c12_r1():
    # [R1/normal] valor moderado fib4(12) pela recorrência
    r = fib4(12)
    assert type(r).__name__ == 'int'
    assert r == 386


def test_c13_r1():
    # [R1/normal] valor moderado fib4(15) pela recorrência
    r = fib4(15)
    assert type(r).__name__ == 'int'
    assert r == 2764


def test_c14_r1():
    # [R1/normal] valor maior fib4(20) verifica eficiência e recorrência
    r = fib4(20)
    assert type(r).__name__ == 'int'
    assert r == 73552


def test_c19_r1():
    # [R1/invalida] entrada negativa fora do domínio dos naturais; regras não definem resultado
    r = fib4(-1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/normal] uso por argumento nomeado com n=7, mesmo resultado do exemplo
    r = fib4(n=7)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c22_r1():
    # [R1/normal] verifica que fib4(n) de valor intermediário segue a recorrência: fib4(11)
    r = fib4(11)
    assert type(r).__name__ == 'int'
    assert r == 200


def test_c23_r1():
    # [R1/normal] verifica valor para n=13 na sequência
    r = fib4(13)
    assert type(r).__name__ == 'int'
    assert r == 744


def test_c24_r1():
    # [R1/normal] verifica valor para n=30 para eficiência sem recursão
    r = fib4(30)
    assert type(r).__name__ == 'int'
    assert r == 52080824
