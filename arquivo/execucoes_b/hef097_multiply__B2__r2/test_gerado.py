"""Testes gerados pela condição B2 (agente v2) para hef097_multiply."""

import math

import pytest

from alvo import multiply


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: unidades 8 e 2 -> 16
    assert multiply(148, 412) == 16


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: unidades 9 e 8 -> 72
    assert multiply(19, 28) == 72


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: unidade 0 em um dos operandos -> 0
    assert multiply(2020, 1851) == 0


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com negativo: unidades 4 e 5 -> 20 (sinal ignorado)
    assert multiply(14, -15) == 20


def test_c5_r1():
    # [R1/normal] Ambos os operandos negativos: unidades 3 e 7 -> 21
    assert multiply(-13, -17) == 21


def test_c6_r1():
    # [R1/normal] Ambos negativos com unidades 2 e 9 -> 18
    assert multiply(-22, -39) == 18


def test_c7_r1():
    # [R1/normal] Primeiro operando negativo, segundo positivo: unidades 1 e 6 -> 6
    assert multiply(-11, 26) == 6


def test_c8_r1():
    # [R1/normal] Unidades 5 e 5 -> 25 (resultado com dois dígitos)
    assert multiply(15, 25) == 25


def test_c9_r1():
    # [R1/normal] Unidades 7 e 7 -> 49
    assert multiply(7, 7) == 49


def test_c10_r1():
    # [R1/normal] Unidades 3 e 4 -> 12
    assert multiply(23, 14) == 12


def test_c11_r1():
    # [R1/normal] Unidades 6 e 8 -> 48 com números grandes
    assert multiply(1236, 9998) == 48


def test_c12_r1():
    # [R1/normal] Unidades 9 e 9 -> 81 com números multi-dígito
    assert multiply(4569, 1239) == 81


def test_c13_r1():
    # [R1/fronteira] Zero como primeiro operando -> 0
    assert multiply(0, 9) == 0


def test_c14_r1():
    # [R1/fronteira] Zero como segundo operando -> 0
    assert multiply(9, 0) == 0


def test_c15_r1():
    # [R1/fronteira] Ambos zero -> 0
    assert multiply(0, 0) == 0


def test_c16_r1():
    # [R1/fronteira] Unidade 1 em ambos -> 1
    assert multiply(1, 1) == 1


def test_c17_r1():
    # [R1/fronteira] Unidade 1 e unidade 9 -> 9
    assert multiply(11, 19) == 9


def test_c18_r1():
    # [R1/fronteira] Operandos de um único dígito 9 e 1 -> 9
    assert multiply(9, 1) == 9


def test_c19_r1():
    # [R1/fronteira] Operandos de um único dígito com unidade 0 e 5 -> 0
    assert multiply(10, 5) == 0


def test_c20_r1():
    # [R1/fronteira] Zero negativo tratado como zero -> 0
    assert multiply(-10, 7) == 0
