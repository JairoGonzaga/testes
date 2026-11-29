"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef055_fib."""

import math

import pytest

from alvo import fib


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: fib(10) deve retornar 55
    r = fib(10)
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: fib(1) deve retornar 1
    r = fib(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: fib(8) deve retornar 21
    r = fib(8)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c5_r1():
    # [R1/fronteira] Segunda entrada da sequência, n=2
    r = fib(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] Terceira entrada da sequência, n=3
    r = fib(3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] Valor pequeno intermediário, n=4
    r = fib(4)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Valor pequeno intermediário, n=5
    r = fib(5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] Valor pequeno intermediário, n=6
    r = fib(6)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c10_r1():
    # [R1/normal] Valor pequeno intermediário, n=7
    r = fib(7)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c11_r1():
    # [R1/normal] Valor pequeno intermediário, n=9
    r = fib(9)
    assert type(r).__name__ == 'int'
    assert r == 34


def test_c12_r1():
    # [R1/normal] Valor pequeno intermediário, n=12
    r = fib(12)
    assert type(r).__name__ == 'int'
    assert r == 144


def test_c13_r1():
    # [R1/normal] Valor moderado, n=15
    r = fib(15)
    assert type(r).__name__ == 'int'
    assert r == 610


def test_c14_r1():
    # [R1/normal] Valor moderado, n=20
    r = fib(20)
    assert type(r).__name__ == 'int'
    assert r == 6765


def test_c15_r1():
    # [R1/normal] Valor moderado, n=25
    r = fib(25)
    assert type(r).__name__ == 'int'
    assert r == 75025


def test_c16_r1():
    # [R1/normal] Valor moderado, n=30
    r = fib(30)
    assert type(r).__name__ == 'int'
    assert r == 832040


def test_c17_r1():
    # [R1/normal] Entrada passada como keyword argument n
    r = fib(n=10)
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c18_r1():
    # [R1/normal] Entrada passada como keyword argument n, valor pequeno
    r = fib(n=3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/invalida] Entrada zero, fora do domínio de índices positivos da sequência
    r = fib(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/invalida] Entrada negativa, fora do domínio descrito pela assinatura/regra
    r = fib(-1)
    assert type(r).__name__ == 'int'
    assert r == 0
