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
    # [R1/normal] exemplo da docstring fib4(5) = 4
    r = fib4(5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c6_r1():
    # [R1/normal] exemplo da docstring fib4(6) = 8
    r = fib4(6)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c7_r1():
    # [R1/normal] exemplo da docstring fib4(7) = 14
    r = fib4(7)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c8_r1():
    # [R1/normal] primeiro termo após os casos base, n=4 (recorrência com os quatro termos anteriores)
    r = fib4(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c9_r1():
    # [R1/normal] n=8 verifica a recorrência além dos exemplos da docstring
    r = fib4(8)
    assert type(r).__name__ == 'int'
    assert r == 28


def test_c10_r1():
    # [R1/normal] n=9 verifica a recorrência com valores intermediários
    r = fib4(9)
    assert type(r).__name__ == 'int'
    assert r == 54


def test_c11_r1():
    # [R1/normal] n=10 verifica a recorrência com valor maior
    r = fib4(10)
    assert type(r).__name__ == 'int'
    assert r == 104


def test_c12_r1():
    # [R1/normal] n=12 verifica a recorrência com valor moderado
    r = fib4(12)
    assert type(r).__name__ == 'int'
    assert r == 386


def test_c13_r1():
    # [R1/normal] n=15 verifica eficiência e correção para entrada pequena porém maior
    r = fib4(15)
    assert type(r).__name__ == 'int'
    assert r == 2764


def test_c14_r1():
    # [R1/fronteira] fronteira inferior do domínio n=0 já coberta; aqui n=1 com argumento nomeado
    r = fib4(n=1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] fronteira entre caso base e recorrência: n=3 com argumento nomeado
    r = fib4(n=3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] fronteira entre caso base e recorrência: n=4 com argumento nomeado
    r = fib4(n=4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] n=20 próximo de valores maiores, testa ausência de recursão ineficiente
    r = fib4(20)
    assert type(r).__name__ == 'int'
    assert r == 73552


def test_c18_r1():
    # [R1/fronteira] n=30 testa eficiência com entrada ainda pequena
    r = fib4(30)
    assert type(r).__name__ == 'int'
    assert r == 52080824


def test_c19_r1():
    # [R1/invalida] n negativo está fora do domínio definido pelas regras (sequência definida apenas para n>=0)
    r = fib4(-1)
    assert type(r).__name__ == 'int'
    assert r == 0
