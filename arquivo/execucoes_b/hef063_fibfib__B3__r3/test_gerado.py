"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef063_fibfib."""

import math

import pytest

from alvo import fibfib


def test_c1_r1():
    # [R1/fronteira] caso base fibfib(0) == 0 (limite inferior do domínio)
    r = fibfib(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/fronteira] caso base fibfib(1) == 0 (exemplo da docstring)
    r = fibfib(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/fronteira] caso base fibfib(2) == 1
    r = fibfib(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] primeiro valor pela recorrência: fibfib(3) = fibfib(2)+fibfib(1)+fibfib(0)
    r = fibfib(3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] fibfib(4) usando a recorrência com valores já calculados
    r = fibfib(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] fibfib(5) (exemplo da docstring)
    r = fibfib(5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] fibfib(6) pela recorrência
    r = fibfib(6)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c8_r1():
    # [R1/normal] fibfib(7) pela recorrência
    r = fibfib(7)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c9_r1():
    # [R1/normal] fibfib(8) (exemplo da docstring)
    r = fibfib(8)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c10_r1():
    # [R1/normal] fibfib(9) pela recorrência
    r = fibfib(9)
    assert type(r).__name__ == 'int'
    assert r == 44


def test_c11_r1():
    # [R1/normal] fibfib(10) pela recorrência
    r = fibfib(10)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c12_r1():
    # [R1/normal] fibfib(12) pela recorrência, valor moderado
    r = fibfib(12)
    assert type(r).__name__ == 'int'
    assert r == 274


def test_c13_r1():
    # [R1/normal] fibfib(15) pela recorrência, verifica eficiência de cálculo sem explodir o tempo
    r = fibfib(15)
    assert type(r).__name__ == 'int'
    assert r == 1705


def test_c14_r1():
    # [R1/normal] fibfib(20) pela recorrência, valor maior para checar eficiência
    r = fibfib(20)
    assert type(r).__name__ == 'int'
    assert r == 35890


def test_c15_r1():
    # [R1/normal] chamada com argumento nomeado n, conforme a assinatura
    r = fibfib(n=5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c16_r1():
    # [R1/normal] chamada com argumento nomeado n no caso base n=2
    r = fibfib(n=2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] n=30 para verificar que o cálculo permanece eficiente em entrada maior
    r = fibfib(30)
    assert type(r).__name__ == 'int'
    assert r == 15902591


def test_c19_r1():
    # [R1/invalida] n negativo está fora do domínio das regras (sequência definida apenas para n >= 0)
    r = fibfib(-1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/invalida] n negativo de maior módulo, fora do domínio definido pelas regras
    r = fibfib(-5)
    assert type(r).__name__ == 'int'
    assert r == 1
