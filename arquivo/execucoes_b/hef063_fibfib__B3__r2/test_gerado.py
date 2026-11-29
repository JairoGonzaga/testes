"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef063_fibfib."""

import math

import pytest

from alvo import fibfib


def test_c1_r1():
    # [R1/fronteira] caso base fibfib(0) == 0
    r = fibfib(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/fronteira] caso base fibfib(1) == 0
    r = fibfib(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/fronteira] caso base fibfib(2) == 1
    r = fibfib(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] primeiro termo da recorrência, n=3 (fibfib(2)+fibfib(1)+fibfib(0))
    r = fibfib(3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] exemplo da docstring fibfib(5) == 4
    r = fibfib(5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c6_r1():
    # [R1/normal] exemplo da docstring fibfib(8) == 24
    r = fibfib(8)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c7_r1():
    # [R1/normal] n=4, verifica a recorrência logo após os casos base
    r = fibfib(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/normal] n=6, valor intermediário pequeno
    r = fibfib(6)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c9_r1():
    # [R1/normal] n=7, verifica crescimento da sequência
    r = fibfib(7)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c10_r1():
    # [R1/normal] n=10, valor maior para checar eficiência e consistência da recorrência
    r = fibfib(10)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c11_r1():
    # [R1/normal] n=12, valor moderadamente grande
    r = fibfib(12)
    assert type(r).__name__ == 'int'
    assert r == 274


def test_c12_r1():
    # [R1/normal] n=15, valor grande porém rápido de calcular
    r = fibfib(15)
    assert type(r).__name__ == 'int'
    assert r == 1705


def test_c13_r1():
    # [R1/fronteira] entrada passada como keyword argument n=0
    r = fibfib(n=0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] entrada passada como keyword argument n=2
    r = fibfib(n=2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/normal] keyword argument n=5, mesmo resultado do exemplo posicional
    r = fibfib(n=5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c16_r1():
    # [R1/normal] n=9, valor intermediário para checar a recorrência
    r = fibfib(9)
    assert type(r).__name__ == 'int'
    assert r == 44


def test_c17_r1():
    # [R1/normal] n=11, verifica a recorrência com valores crescentes
    r = fibfib(11)
    assert type(r).__name__ == 'int'
    assert r == 149


def test_c18_r1():
    # [R1/normal] n=20, valor maior para verificar eficiência da implementação
    r = fibfib(20)
    assert type(r).__name__ == 'int'
    assert r == 35890


def test_c19_r1():
    # [R1/normal] n=25, valor grande para verificar eficiência (cálculo deve ser rápido)
    r = fibfib(25)
    assert type(r).__name__ == 'int'
    assert r == 755476


def test_c20_r1():
    # [R1/normal] n=30, valor grande que exige algoritmo eficiente (não exponencial ingênuo)
    r = fibfib(30)
    assert type(r).__name__ == 'int'
    assert r == 15902591
