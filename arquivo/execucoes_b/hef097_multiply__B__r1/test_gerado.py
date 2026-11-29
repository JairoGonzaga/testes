"""Testes gerados pela condição B (agente) para hef097_multiply."""

import math

import pytest

from alvo import multiply


def test_c1_r1():
    # [R1/normal] Produto dos algarismos das unidades de dois inteiros positivos (148 e 412 -> 8 e 2 -> 16)
    assert multiply(148, 412) == 16


def test_c2_r1():
    # [R1/normal] Produto dos algarismos das unidades (19 e 28 -> 9 e 8 -> 72)
    assert multiply(19, 28) == 72


def test_c3_r1():
    # [R1/normal] Algarismo das unidades igual a zero em um dos operandos resulta em 0 (2020 e 1851 -> 0 e 1 -> 0)
    assert multiply(2020, 1851) == 0


def test_c4_r1():
    # [R1/normal] Operando negativo: usa o algarismo das unidades do valor absoluto (14 e -15 -> 4 e 5 -> 20)
    assert multiply(14, -15) == 20


def test_c5_r1():
    # [R1/fronteira] Ambos os operandos são zero (algarismo das unidades 0 em ambos -> 0)
    assert multiply(0, 0) == 0


def test_c6_r1():
    # [R1/fronteira] Algarismos das unidades iguais a 1 em ambos os operandos (11 e 21 -> 1 e 1 -> 1)
    assert multiply(11, 21) == 1


def test_c7_r1():
    # [R1/fronteira] Algarismos das unidades iguais a 9 em ambos os operandos (9 e 99 -> 9 e 9 -> 81)
    assert multiply(9, 99) == 81


def test_c8_r1():
    # [R1/fronteira] Um único algarismo positivo como operando (7 e 5 -> 7 e 5 -> 35)
    assert multiply(7, 5) == 35


def test_c9_r1():
    # [R1/fronteira] Ambos os operandos negativos: usa o valor absoluto das unidades (-12 e -34 -> 2 e 4 -> 8)
    assert multiply(-12, -34) == 8


def test_c10_r1():
    # [R1/fronteira] Zero em um operando e algarismo não nulo no outro resulta em 0 (0 e 7 -> 0 e 7 -> 0)
    assert multiply(0, 7) == 0
