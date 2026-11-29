"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef097_multiply."""

import math

import pytest

from alvo import multiply


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: unidades 8 e 2 geram 16
    r = multiply(148, 412)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: unidades 9 e 8 geram 72
    r = multiply(19, 28)
    assert type(r).__name__ == 'int'
    assert r == 72


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: unidade 0 em um dos operandos zera o produto
    r = multiply(2020, 1851)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com negativo: unidades 4 e 5 geram 20
    r = multiply(14, -15)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c5_r1():
    # [R1/normal] Ambos os operandos com unidade 1 geram 1
    r = multiply(11, 21)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Unidades 3 e 7 geram 21
    r = multiply(13, 27)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c7_r1():
    # [R1/normal] Unidades 5 e 5 geram 25
    r = multiply(5, 15)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c8_r1():
    # [R1/normal] Unidades 6 e 4 geram 24
    r = multiply(36, 44)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c9_r1():
    # [R1/normal] Unidades 2 e 3 geram 6, operandos de um dígito
    r = multiply(2, 3)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c10_r1():
    # [R1/normal] Unidades 7 e 9 geram 63
    r = multiply(7, 9)
    assert type(r).__name__ == 'int'
    assert r == 63


def test_c11_r1():
    # [R1/fronteira] Limite inferior de unidade: zero em ambos os operandos
    r = multiply(10, 20)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Limite superior de unidade: 9 e 9 geram 81
    r = multiply(99, 9)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c13_r1():
    # [R1/fronteira] Zero como primeiro operando de um dígito zera o produto
    r = multiply(0, 7)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Zero como segundo operando de um dígito zera o produto
    r = multiply(8, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Ambos os operandos zero geram 0
    r = multiply(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Dois negativos: unidades 2 e 3 de -12 e -13 geram 6
    r = multiply(-12, -13)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c17_r1():
    # [R1/fronteira] Primeiro negativo, unidade 1 em -21 e unidade 5 em 25, geram -5 ou 5 conforme o sinal definido pela regra
    r = multiply(-21, 25)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c18_r1():
    # [R1/fronteira] Segundo negativo com unidade 0 zera o produto
    r = multiply(33, -40)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] Unidade 1 no segundo operando é neutra para a unidade do primeiro
    r = multiply(46, 1)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c20_r1():
    # [R1/fronteira] Valores de dois dígitos com unidades 9 e 1 geram 9
    r = multiply(19, 81)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c21_r1():
    # [R1/invalida] Entrada não inteira: float fora do domínio de inteiros, sem comportamento definido nas regras
    r = multiply(1.5, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.0, rel=1e-06, abs=1e-06)
