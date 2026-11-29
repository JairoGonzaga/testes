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
    # [R1/normal] Exemplo da docstring: unidade 0 em um dos operandos resulta em 0
    r = multiply(2020, 1851)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com operando negativo: unidades 4 e 5 geram 20
    r = multiply(14, -15)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c5_r1():
    # [R1/normal] Ambos os números com um único dígito
    r = multiply(3, 4)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c6_r1():
    # [R1/normal] Ambos os números são zero
    r = multiply(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Primeiro operando zero, segundo com unidade não nula
    r = multiply(0, 7)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Segundo operando zero, primeiro com unidade não nula
    r = multiply(9, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Unidades 1 e 1: produto 1 (elemento neutro)
    r = multiply(11, 21)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/normal] Unidades 9 e 9: produto 81, verificando que o resultado pode ter dois dígitos
    r = multiply(9, 9)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c11_r1():
    # [R1/normal] Números grandes cujas unidades são 3 e 7, gerando 21
    r = multiply(1234, 5677)
    assert type(r).__name__ == 'int'
    assert r == 28


def test_c12_r1():
    # [R1/normal] Ambos os operandos negativos com unidades 2 e 3, gerando 6
    r = multiply(-12, -13)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c13_r1():
    # [R1/normal] Primeiro negativo, segundo positivo com unidades 6 e 4, gerando 24
    r = multiply(-6, 14)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c14_r1():
    # [R1/fronteira] Unidade 9 contra unidade 0 do outro operando, confirmando o zero
    r = multiply(19, 30)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Dezena 0 e unidade 1 contra dezena 9 e unidade 1 (somente a unidade importa)
    r = multiply(1, 91)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Unidade 0 com operando negativo, produto deve ser 0
    r = multiply(-20, 7)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Números de um dígito com unidades 1 e 9 (limite inferior e superior do dígito)
    r = multiply(1, 9)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c18_r1():
    # [R1/fronteira] Número 10 (unidade 0) contra número 5, produto 0
    r = multiply(10, 5)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] Unidades 5 e 5 geram 25, unidade final 5
    r = multiply(15, 25)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c20_r1():
    # [R1/fronteira] Negativo com unidade 1 contra negativo com unidade 1
    r = multiply(-1, -11)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Números de três dígitos com unidades 4 e 6, gerando 24
    r = multiply(204, 316)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c22_r1():
    # [R1/normal] Entrada muito grande com unidades 7 e 8, gerando 56
    r = multiply(1000000007, 98765438)
    assert type(r).__name__ == 'int'
    assert r == 56
