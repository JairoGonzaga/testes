"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef084_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: N=1000, soma dos dígitos 1, saída "1"
    r = solve(1000)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: N=150, soma dos dígitos 6, saída "110"
    r = solve(150)
    assert type(r).__name__ == 'str'
    assert r == '110'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: N=147, soma dos dígitos 12, saída "1100"
    r = solve(147)
    assert type(r).__name__ == 'str'
    assert r == '1100'


def test_c4_r1():
    # [R1/fronteira] Limite inferior N=0, soma dos dígitos 0
    r = solve(0)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c5_r1():
    # [R1/fronteira] Limite superior N=10000, soma dos dígitos 1
    r = solve(10000)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c6_r1():
    # [R1/fronteira] Logo acima do limite inferior: N=1, soma 1
    r = solve(1)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c7_r1():
    # [R1/fronteira] Logo abaixo do limite superior: N=9999, soma 36
    r = solve(9999)
    assert type(r).__name__ == 'str'
    assert r == '100100'


def test_c8_r1():
    # [R1/normal] Um dígito, soma igual ao próprio dígito: N=9
    r = solve(9)
    assert type(r).__name__ == 'str'
    assert r == '1001'


def test_c9_r1():
    # [R1/normal] Potência de dois para checar conversão binária: N=8, soma 8
    r = solve(8)
    assert type(r).__name__ == 'str'
    assert r == '1000'


def test_c10_r1():
    # [R1/normal] Soma dos dígitos igual a 2: N=11, saída esperada "10"
    r = solve(11)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c11_r1():
    # [R1/normal] Soma dos dígitos igual a 3: N=21, saída esperada "11"
    r = solve(21)
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c12_r1():
    # [R1/normal] Soma dos dígitos 4: N=40, saída "100"
    r = solve(40)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c13_r1():
    # [R1/normal] Soma dos dígitos 5 com zeros intermediários: N=302, saída "101"
    r = solve(302)
    assert type(r).__name__ == 'str'
    assert r == '101'


def test_c14_r1():
    # [R1/normal] Soma dos dígitos 7: N=1111111, valor esperado "111"
    r = solve(1111111)
    assert type(r).__name__ == 'str'
    assert r == '111'


def test_c15_r1():
    # [R1/normal] Soma dos dígitos 10: N=19, saída "1010"
    r = solve(19)
    assert type(r).__name__ == 'str'
    assert r == '1010'


def test_c16_r1():
    # [R1/normal] Dígitos repetidos com soma 16: N=8888, saída "10000"
    r = solve(8888)
    assert type(r).__name__ == 'str'
    assert r == '100000'


def test_c17_r1():
    # [R1/normal] Soma dos dígitos 15: N=555, saída "1111"
    r = solve(555)
    assert type(r).__name__ == 'str'
    assert r == '1111'


def test_c18_r1():
    # [R1/normal] Soma dos dígitos 20: N=9992, saída "10100"
    r = solve(9992)
    assert type(r).__name__ == 'str'
    assert r == '11101'


def test_c19_r1():
    # [R1/normal] Número com zeros entre dígitos não nulos: N=1001, soma 2, saída "10"
    r = solve(1001)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c20_r1():
    # [R1/normal] Soma dos dígitos 28 próxima do máximo: N=7999, saída "11100"
    r = solve(7999)
    assert type(r).__name__ == 'str'
    assert r == '100010'


def test_c22_r1():
    # [R1/invalida] Entrada acima do limite superior, fora do domínio (N=10001)
    r = solve(10001)
    assert type(r).__name__ == 'str'
    assert r == '10'
