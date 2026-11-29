"""Testes gerados pela condição B2 (agente v2) para hef055_fib."""

import math

import pytest

from alvo import fib


def test_c1_r1():
    # [R1/normal] fib(10) deve retornar 55, exemplo explícito da docstring
    assert fib(10) == 55


def test_c2_r1():
    # [R1/normal] fib(1) deve retornar 1, exemplo explícito da docstring
    assert fib(1) == 1


def test_c3_r1():
    # [R1/normal] fib(8) deve retornar 21, exemplo explícito da docstring
    assert fib(8) == 21


def test_c4_r1():
    # [R1/normal] fib(2) deve retornar 1, segundo termo da sequência de Fibonacci
    assert fib(2) == 1


def test_c5_r1():
    # [R1/normal] fib(3) deve retornar 2, soma dos dois termos anteriores (1+1)
    assert fib(3) == 2


def test_c6_r1():
    # [R1/normal] fib(4) deve retornar 3
    assert fib(4) == 3


def test_c7_r1():
    # [R1/normal] fib(5) deve retornar 5
    assert fib(5) == 5


def test_c8_r1():
    # [R1/normal] fib(6) deve retornar 8
    assert fib(6) == 8


def test_c9_r1():
    # [R1/normal] fib(7) deve retornar 13
    assert fib(7) == 13


def test_c10_r1():
    # [R1/normal] fib(9) deve retornar 34
    assert fib(9) == 34


def test_c11_r1():
    # [R1/normal] fib(11) deve retornar 89
    assert fib(11) == 89


def test_c12_r1():
    # [R1/normal] fib(12) deve retornar 144
    assert fib(12) == 144


def test_c13_r1():
    # [R1/normal] fib(15) deve retornar 610
    assert fib(15) == 610


def test_c14_r1():
    # [R1/normal] fib(20) deve retornar 6765
    assert fib(20) == 6765


def test_c15_r1():
    # [R1/normal] fib(30) deve retornar 832040
    assert fib(30) == 832040


def test_c16_r1():
    # [R1/fronteira] fib(0) é o termo inicial da sequência, deve retornar 0
    assert fib(0) == 0


def test_c17_r1():
    # [R1/fronteira] fronteira inferior de n: fib(1) retorna 1, lado de n=1 do limite com n=0
    assert fib(1) == 1


def test_c18_r1():
    # [R1/fronteira] fronteira entre n=2 e n=1: ambos retornam 1
    assert fib(2) == 1


def test_c19_r1():
    # [R1/fronteira] valor grande para verificar que não há overflow em inteiros Python
    assert fib(90) == 2880067194370816120


def test_c20_r1():
    # [R1/fronteira] fib(100) é um inteiro grande exato, verificando precisão para n elevado
    assert fib(100) == 354224848179261915075
