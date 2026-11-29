"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef055_fib."""

import math

import pytest

from alvo import fib


def test_c1_r1():
    # [R1/normal] Exemplo da docstring fib(10) deve retornar 55
    r = fib(10)
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c2_r1():
    # [R1/normal] Exemplo da docstring fib(1) deve retornar 1
    r = fib(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring fib(8) deve retornar 21
    r = fib(8)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c4_r1():
    # [R1/fronteira] Menor entrada positiva fib(0) no limite inferior do domínio
    r = fib(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] Entrada n=2, primeiro caso em que o resultado é 1 pela soma de dois termos anteriores
    r = fib(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] Entrada n=3, transição logo após o segundo termo
    r = fib(3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] Entrada n=4, valor intermediário pequeno
    r = fib(4)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Entrada n=5, valor intermediário pequeno
    r = fib(5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] Entrada n=6, valor intermediário pequeno
    r = fib(6)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c10_r1():
    # [R1/normal] Entrada n=7, valor intermediário pequeno
    r = fib(7)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c11_r1():
    # [R1/normal] Entrada n=9, valor intermediário pequeno
    r = fib(9)
    assert type(r).__name__ == 'int'
    assert r == 34


def test_c12_r1():
    # [R1/normal] Entrada n=11, valor intermediário pequeno
    r = fib(11)
    assert type(r).__name__ == 'int'
    assert r == 89


def test_c13_r1():
    # [R1/normal] Entrada n=12, valor intermediário pequeno
    r = fib(12)
    assert type(r).__name__ == 'int'
    assert r == 144


def test_c14_r1():
    # [R1/normal] Entrada n=15, valor intermediário pequeno
    r = fib(15)
    assert type(r).__name__ == 'int'
    assert r == 610


def test_c15_r1():
    # [R1/normal] Entrada n=20, valor maior para verificar a sequência
    r = fib(20)
    assert type(r).__name__ == 'int'
    assert r == 6765


def test_c16_r1():
    # [R1/normal] Entrada n=30, valor maior para verificar a sequência
    r = fib(30)
    assert type(r).__name__ == 'int'
    assert r == 832040


def test_c17_r1():
    # [R1/normal] Entrada passada como argumento nomeado n=10
    r = fib(n=10)
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c18_r1():
    # [R1/invalida] Entrada negativa fora do domínio dos inteiros não negativos
    r = fib(-1)
    assert type(r).__name__ == 'int'
    assert r == 0
