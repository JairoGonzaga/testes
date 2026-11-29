"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef053_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2 + 3
    r = add(2, 3)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 5 + 7
    r = add(5, 7)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c3_r1():
    # [R1/normal] Soma de dois zeros
    r = add(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Zero como primeiro operando
    r = add(0, 7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c5_r1():
    # [R1/normal] Zero como segundo operando
    r = add(7, 0)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c6_r1():
    # [R1/normal] Soma de dois inteiros positivos pequenos
    r = add(1, 1)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] Soma de dois números negativos
    r = add(-2, -3)
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c8_r1():
    # [R1/normal] Soma de positivo com negativo resultando em positivo
    r = add(5, -2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c9_r1():
    # [R1/normal] Soma de positivo com negativo resultando em negativo
    r = add(2, -5)
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c10_r1():
    # [R1/normal] Soma de positivo com negativo resultando em zero
    r = add(4, -4)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Soma de inteiros negativo e zero
    r = add(-6, 0)
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c12_r1():
    # [R1/normal] Operandos iguais
    r = add(9, 9)
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c13_r1():
    # [R1/normal] Soma com argumentos nomeados x e y
    r = add(x=3, y=4)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c14_r1():
    # [R1/normal] Soma com um argumento posicional e outro nomeado
    r = add(3, y=10)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c16_r1():
    # [R1/fronteira] Um operando igual a 1 e outro igual a -1 (fronteira do sinal)
    r = add(1, -1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Soma de 1 com 0 (menor inteiro positivo com zero)
    r = add(1, 0)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Soma de -1 com 0 (menor inteiro negativo com zero)
    r = add(-1, 0)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c19_r1():
    # [R1/fronteira] Soma de números grandes pequenos o bastante para inteiros Python
    r = add(1000000, 2000000)
    assert type(r).__name__ == 'int'
    assert r == 3000000
