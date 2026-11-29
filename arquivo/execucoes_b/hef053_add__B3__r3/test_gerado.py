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
    # [R1/normal] Ambos os operandos zero
    r = add(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Zero como primeiro operando
    r = add(0, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c5_r1():
    # [R1/normal] Zero como segundo operando
    r = add(4, 0)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c6_r1():
    # [R1/normal] Soma de dois inteiros positivos pequenos
    r = add(1, 1)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] Inteiro negativo somado a positivo, resultado positivo
    r = add(-2, 5)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Inteiro positivo somado a negativo, resultado negativo
    r = add(3, -8)
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c9_r1():
    # [R1/normal] Dois inteiros negativos
    r = add(-4, -6)
    assert type(r).__name__ == 'int'
    assert r == -10


def test_c10_r1():
    # [R1/normal] Soma cancelando-se: x + (-x)
    r = add(7, -7)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Operandos iguais
    r = add(9, 9)
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c12_r1():
    # [R1/normal] Operandos passados como argumentos nomeados
    r = add(x=10, y=15)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c13_r1():
    # [R1/normal] Um argumento posicional e outro nomeado
    r = add(3, y=4)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c14_r1():
    # [R1/fronteira] Inteiro com um dígito e valor um como limite inferior de positivos
    r = add(1, 0)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Limite -1 com 1 produzindo zero
    r = add(-1, 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Cruzamento do zero: -1 + 0
    r = add(-1, 0)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/fronteira] Cruzamento do zero: 0 + 1
    r = add(0, 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Valores grandes porém pequenos para aritmética
    r = add(1000, 2000)
    assert type(r).__name__ == 'int'
    assert r == 3000


def test_c19_r1():
    # [R1/fronteira] Soma de grandes negativos
    r = add(-1000, -2500)
    assert type(r).__name__ == 'int'
    assert r == -3500


def test_c21_r1():
    # [R1/invalida] Entrada fora do tipo int como y: float não é inteiro segundo a assinatura
    r = add(2, 1.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.5, rel=1e-06, abs=1e-06)
