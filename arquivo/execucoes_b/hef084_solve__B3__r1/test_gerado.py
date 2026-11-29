"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef084_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: N=1000, soma dos dígitos 1, saída '1'
    r = solve(1000)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c2_r1():
    # [R1/normal] Exemplo da especificação: N=150, soma dos dígitos 6, saída '110'
    r = solve(150)
    assert type(r).__name__ == 'str'
    assert r == '110'


def test_c3_r1():
    # [R1/normal] Exemplo da especificação: N=147, soma dos dígitos 12, saída '1100'
    r = solve(147)
    assert type(r).__name__ == 'str'
    assert r == '1100'


def test_c4_r1():
    # [R1/fronteira] Limite inferior N=0: soma dos dígitos 0, binário '0'
    r = solve(0)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c5_r1():
    # [R1/fronteira] N=1: menor valor positivo, soma 1, saída '1'
    r = solve(1)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c6_r1():
    # [R1/fronteira] N=9: um único dígito de valor máximo, soma 9, saída '1001'
    r = solve(9)
    assert type(r).__name__ == 'str'
    assert r == '1001'


def test_c7_r1():
    # [R1/fronteira] N=10: primeiro número com dois dígitos, soma 1, saída '1'
    r = solve(10)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c8_r1():
    # [R1/fronteira] N=10000: limite superior do domínio, soma 1, saída '1'
    r = solve(10000)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c9_r1():
    # [R1/fronteira] N=9999: limite superior de dígitos, soma 36, saída '100100'
    r = solve(9999)
    assert type(r).__name__ == 'str'
    assert r == '100100'


def test_c10_r1():
    # [R1/normal] N=99: soma 18, saída '10010'
    r = solve(99)
    assert type(r).__name__ == 'str'
    assert r == '10010'


def test_c11_r1():
    # [R1/normal] N=100: soma 1, saída '1'
    r = solve(100)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c12_r1():
    # [R1/normal] N=101: soma 2, saída '10'
    r = solve(101)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c13_r1():
    # [R1/normal] N=2: soma 2, saída '10'
    r = solve(2)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c14_r1():
    # [R1/normal] N=3: soma 3, saída '11'
    r = solve(3)
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c15_r1():
    # [R1/normal] N=4: soma 4, saída '100'
    r = solve(4)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c16_r1():
    # [R1/normal] N=1234: soma 10, saída '1010'
    r = solve(1234)
    assert type(r).__name__ == 'str'
    assert r == '1010'


def test_c17_r1():
    # [R1/normal] N=5000: soma 5, saída '101'
    r = solve(5000)
    assert type(r).__name__ == 'str'
    assert r == '101'


def test_c18_r1():
    # [R1/normal] N=7777: soma 28, saída '11100'
    r = solve(7777)
    assert type(r).__name__ == 'str'
    assert r == '11100'


def test_c19_r1():
    # [R1/normal] N=8888: soma 32, saída '100000'
    r = solve(8888)
    assert type(r).__name__ == 'str'
    assert r == '100000'


def test_c20_r1():
    # [R1/normal] N=500: soma 5, saída '101'
    r = solve(500)
    assert type(r).__name__ == 'str'
    assert r == '101'


def test_c21_r1():
    # [R1/normal] N=40: soma 4, saída '100'
    r = solve(40)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c22_r1():
    # [R1/normal] N=1111: soma 4, saída '100'
    r = solve(1111)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c24_r1():
    # [R1/invalida] N acima do limite superior 10000; regras não definem o comportamento, caso de robustez
    r = solve(10001)
    assert type(r).__name__ == 'str'
    assert r == '10'
