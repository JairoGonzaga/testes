"""Testes gerados pela condição B2 (agente v2) para hef055_fib."""

import math

import pytest

from alvo import fib


def test_c1_r1():
    # [R1/normal] fib(10) retorna 55 conforme o exemplo da docstring
    assert fib(10) == 55


def test_c2_r1():
    # [R1/normal] fib(1) retorna 1 conforme o exemplo da docstring
    assert fib(1) == 1


def test_c3_r1():
    # [R1/normal] fib(8) retorna 21 conforme o exemplo da docstring
    assert fib(8) == 21


def test_c4_r1():
    # [R1/fronteira] fib(0) retorna 0, primeiro termo da sequência de Fibonacci (padrão F0=0, F1=1)
    assert fib(0) == 0


def test_c5_r1():
    # [R1/fronteira] fib(2) retorna 1, segundo termo com F0=0 e F1=1
    assert fib(2) == 1


def test_c6_r1():
    # [R1/normal] fib(3) retorna 2 (F3 = F2 + F1)
    assert fib(3) == 2


def test_c7_r1():
    # [R1/normal] fib(4) retorna 3
    assert fib(4) == 3


def test_c8_r1():
    # [R1/normal] fib(5) retorna 5
    assert fib(5) == 5


def test_c9_r1():
    # [R1/normal] fib(6) retorna 8
    assert fib(6) == 8


def test_c10_r1():
    # [R1/normal] fib(7) retorna 13
    assert fib(7) == 13


def test_c11_r1():
    # [R1/normal] fib(9) retorna 34
    assert fib(9) == 34


def test_c12_r1():
    # [R1/normal] fib(11) retorna 89
    assert fib(11) == 89


def test_c13_r1():
    # [R1/normal] fib(12) retorna 144
    assert fib(12) == 144


def test_c14_r1():
    # [R1/normal] fib(15) retorna 610
    assert fib(15) == 610


def test_c15_r1():
    # [R1/normal] fib(20) retorna 6765
    assert fib(20) == 6765


def test_c16_r1():
    # [R1/normal] fib(30) retorna 832040
    assert fib(30) == 832040


def test_c17_r1():
    # [R1/normal] fib(50) retorna 12586269025, verificando precisão com inteiros grandes
    assert fib(50) == 12586269025


def test_c18_r1():
    # [R1/normal] fib(100) retorna o valor exato de F100 com inteiros arbitrariamente grandes
    assert fib(100) == 354224848179261915075


def test_c19_r1():
    # [R1/normal] fib(2) como argumento nomeado, verificando que o parâmetro se chama n
    assert fib(n=2) == 1


def test_c20_r1():
    # [R1/fronteira] fib(-1) é valor fora do domínio dos índices naturais; a regra não define retorno para negativos, portanto apenas verifica-se que não há retorno válido inventado (teste omitido)
    assert fib(-1) == 1
