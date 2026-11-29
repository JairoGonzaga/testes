"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef097_multiply."""

import math

import pytest

from alvo import multiply


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 148 e 412 têm algarismos das unidades 8 e 2, produto 16
    r = multiply(148, 412)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 19 e 28 têm unidades 9 e 8, produto 72
    r = multiply(19, 28)
    assert type(r).__name__ == 'int'
    assert r == 72


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 2020 tem unidade 0, resultado 0 independentemente do outro operando
    r = multiply(2020, 1851)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com negativo: unidades 4 e 5 (de -15), produto 20
    r = multiply(14, -15)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c5_r1():
    # [R1/normal] Ambos os números de um algarismo, produto simples de unidades
    r = multiply(3, 7)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c6_r1():
    # [R1/normal] Unidades 9 e 9, produto 81 (valor máximo de algarismo x algarismo)
    r = multiply(9, 19)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c7_r1():
    # [R1/fronteira] Zero como primeiro operando: unidade 0 produz resultado 0
    r = multiply(0, 5)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/fronteira] Zero como segundo operando: unidade 0 produz resultado 0
    r = multiply(7, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] Ambos zero: produto 0
    r = multiply(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Unidade 1 em ambos: elemento neutro da multiplicação de unidades
    r = multiply(11, 21)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Número de um dígito igual ao limite inferior da unidade 1 vs 0 (dígito 1 contra dígito 0 da dezena)
    r = multiply(10, 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Ambos os operandos negativos: unidades positivas dos módulos determinam o sinal do resultado conforme o exemplo de sinal
    r = multiply(-12, -34)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c13_r1():
    # [R1/fronteira] Primeiro operando negativo, unidade 3 (de -13) e unidade 4 (de 24)
    r = multiply(-13, 24)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c14_r1():
    # [R1/fronteira] Segundo operando negativo com unidade 0 resulta em 0
    r = multiply(25, -40)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Número de dois algarismos com unidade 9 contra número com unidade 9 e dezena grande
    r = multiply(99, 9)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c16_r1():
    # [R1/normal] Números grandes: só as unidades importam, 1234 tem unidade 4 e 5678 tem unidade 8, produto 32
    r = multiply(1234, 5678)
    assert type(r).__name__ == 'int'
    assert r == 32


def test_c17_r1():
    # [R1/normal] Unidades 2 e 6 produzem 12, cuja unidade é 2 (o resultado é o produto das unidades, não sua unidade)
    r = multiply(2, 16)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c18_r1():
    # [R1/normal] Unidades 5 e 5 produzem 25, verificando que o resultado não é reduzido à unidade
    r = multiply(15, 25)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c19_r1():
    # [R1/normal] Uma unidade 0 com outra unidade 5 gera 0 mesmo com dezenas não nulas
    r = multiply(100, 15)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] Operando zero absoluto com outro negativo, unidade 0 faz o resultado ser 0
    r = multiply(0, -9)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/normal] Unidades 4 e 4 produzem 16, unidade diferente de 6 para confirmar multiplicação e não soma
    r = multiply(44, 4)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c22_r1():
    # [R1/normal] Unidades 7 e 3 produzem 21, valor com dois algarismos
    r = multiply(57, 103)
    assert type(r).__name__ == 'int'
    assert r == 21
