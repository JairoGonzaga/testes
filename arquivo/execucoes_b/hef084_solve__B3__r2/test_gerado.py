"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef084_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: N=1000, soma dos dígitos = 1, resultado '1'
    r = solve(1000)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: N=150, soma dos dígitos = 6, resultado '110'
    r = solve(150)
    assert type(r).__name__ == 'str'
    assert r == '110'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: N=147, soma dos dígitos = 12, resultado '1100'
    r = solve(147)
    assert type(r).__name__ == 'str'
    assert r == '1100'


def test_c4_r1():
    # [R1/fronteira] Limite inferior N=0, soma dos dígitos = 0
    r = solve(0)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c5_r1():
    # [R1/fronteira] Limite superior N=10000, soma dos dígitos = 1
    r = solve(10000)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c6_r1():
    # [R1/fronteira] Logo acima do limite inferior: N=1, soma = 1
    r = solve(1)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c7_r1():
    # [R1/fronteira] Logo abaixo do limite superior: N=9999, soma = 36 ('100100')
    r = solve(9999)
    assert type(r).__name__ == 'str'
    assert r == '100100'


def test_c8_r1():
    # [R1/normal] Um único dígito pequeno: N=5, soma = 5 ('101')
    r = solve(5)
    assert type(r).__name__ == 'str'
    assert r == '101'


def test_c9_r1():
    # [R1/normal] Soma dos dígitos igual a 2: N=11, resultado '10'
    r = solve(11)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c10_r1():
    # [R1/normal] Soma dos dígitos igual a 3: N=21, resultado '11'
    r = solve(21)
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c11_r1():
    # [R1/normal] Soma dos dígitos potência de dois: N=8, soma = 8 ('1000')
    r = solve(8)
    assert type(r).__name__ == 'str'
    assert r == '1000'


def test_c12_r1():
    # [R1/normal] Número com todos os dígitos iguais: N=111, soma = 3 ('11')
    r = solve(111)
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c13_r1():
    # [R1/normal] Dígito zero intermediário: N=101, soma = 2 ('10')
    r = solve(101)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c14_r1():
    # [R1/normal] Dígitos 9 em sequência: N=99, soma = 18 ('10010')
    r = solve(99)
    assert type(r).__name__ == 'str'
    assert r == '10010'


def test_c15_r1():
    # [R1/normal] Números de dois dígitos variados: N=42, soma = 6 ('110')
    r = solve(42)
    assert type(r).__name__ == 'str'
    assert r == '110'


def test_c16_r1():
    # [R1/normal] Soma resultando em potência de dois: N=1234, soma = 10 ('1010')
    r = solve(1234)
    assert type(r).__name__ == 'str'
    assert r == '1010'


def test_c17_r1():
    # [R1/normal] Número com dígitos mistos: N=2020, soma = 4 ('100')
    r = solve(2020)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c18_r1():
    # [R1/normal] Soma de dígitos grande com quatro dígitos: N=5555, soma = 20 ('10100')
    r = solve(5555)
    assert type(r).__name__ == 'str'
    assert r == '10100'


def test_c19_r1():
    # [R1/normal] Número 10: soma = 1 ('1')
    r = solve(10)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c20_r1():
    # [R1/normal] Número 100: soma = 1 ('1')
    r = solve(100)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c21_r1():
    # [R1/normal] Número 7: soma = 7 ('111')
    r = solve(7)
    assert type(r).__name__ == 'str'
    assert r == '111'


def test_c22_r1():
    # [R1/normal] Número 3000: soma = 3 ('11')
    r = solve(3000)
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c23_r1():
    # [R1/normal] Número 9000: soma = 9 ('1001')
    r = solve(9000)
    assert type(r).__name__ == 'str'
    assert r == '1001'


def test_c24_r1():
    # [R1/invalida] N acima do limite superior (10001), fora do domínio das regras
    r = solve(10001)
    assert type(r).__name__ == 'str'
    assert r == '10'
