"""Testes gerados pela condição B (agente) para hef097_multiply."""

import math

import pytest

from alvo import multiply


def test_c1_r1():
    # [R1/normal] Produto dos algarismos das unidades de dois números positivos (148 e 412: 8*2=16)
    assert multiply(148, 412) == 16


def test_c2_r1():
    # [R1/normal] Produto dos algarismos das unidades (19 e 28: 9*8=72)
    assert multiply(19, 28) == 72


def test_c3_r1():
    # [R1/normal] Unidade zero em um dos números resulta em zero (2020 e 1851: 0*1=0)
    assert multiply(2020, 1851) == 0


def test_c4_r1():
    # [R1/normal] Um dos argumentos negativo: usa o algarismo das unidades do módulo (14 e -15: 4*5=20)
    assert multiply(14, -15) == 20


def test_c5_r1():
    # [R1/fronteira] Ambos os números de um único algarismo (0 e 0 resultam em 0)
    assert multiply(0, 0) == 0


def test_c6_r1():
    # [R1/fronteira] Maior algarismo das unidades nos dois lados (9 e 9: 81)
    assert multiply(9, 9) == 81


def test_c7_r1():
    # [R1/fronteira] Ambos os argumentos negativos: produto dos algarismos das unidades dos módulos (-13 e -17: 3*7=21)
    assert multiply(-13, -17) == 21
