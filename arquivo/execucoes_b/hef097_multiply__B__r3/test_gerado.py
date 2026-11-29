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
    # [R1/normal] Unidade igual a zero em um dos argumentos resulta em zero (2020 e 1851 -> 0 e 1 -> 0)
    assert multiply(2020, 1851) == 0


def test_c4_r1():
    # [R1/normal] Entrada negativa: o algarismo das unidades de -15 é 5, portanto 4 * 5 = 20
    assert multiply(14, -15) == 20


def test_c5_r1():
    # [R1/fronteira] Zero em ambos os argumentos resulta em zero
    assert multiply(0, 0) == 0


def test_c6_r1():
    # [R1/fronteira] Um único algarismo (0 e 9) resulta em zero, pois o algarismo das unidades de 0 é 0
    assert multiply(0, 9) == 0


def test_c7_r1():
    # [R1/fronteira] Inteiros de um único dígito: 3 e 7 -> 21
    assert multiply(3, 7) == 21


def test_c8_r1():
    # [R1/fronteira] Ambos os argumentos negativos: -13 e -27 -> 3 e 7 -> 21
    assert multiply(-13, -27) == 21


def test_c9_r1():
    # [R1/fronteira] Inteiros grandes: apenas os algarismos das unidades (9 e 9) importam -> 81
    assert multiply(10**30 + 9, 10**30 + 9) == 81
