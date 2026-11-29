"""Testes gerados pela condição B2 (agente v2) para hef044_change_base."""

import math

import pytest

from alvo import change_base


def test_c1_r1():
    # [R1/normal] Conversão de 8 para base 3 gera '22' (exemplo da docstring)
    assert change_base(8, 3) == '22'


def test_c2_r1():
    # [R1/normal] Conversão de 8 para base 2 gera '1000' (exemplo da docstring)
    assert change_base(8, 2) == '1000'


def test_c3_r1():
    # [R1/normal] Conversão de 7 para base 2 gera '111' (exemplo da docstring)
    assert change_base(7, 2) == '111'


def test_c4_r1():
    # [R1/normal] Zero convertido para qualquer base resulta em '0'
    assert change_base(0, 2) == '0'


def test_c5_r1():
    # [R1/normal] Zero na base 9 resulta em '0'
    assert change_base(0, 9) == '0'


def test_c6_r1():
    # [R1/normal] Número 1 em qualquer base resulta em '1'
    assert change_base(1, 5) == '1'


def test_c7_r1():
    # [R1/normal] Número 5 em base 2 resulta em '101'
    assert change_base(5, 2) == '101'


def test_c8_r1():
    # [R1/normal] Número 9 em base 3 resulta em '100'
    assert change_base(9, 3) == '100'


def test_c9_r1():
    # [R1/normal] Número 10 em base 2 resulta em '1010'
    assert change_base(10, 2) == '1010'


def test_c10_r1():
    # [R1/normal] Número 100 em base 2 resulta em '1100100'
    assert change_base(100, 2) == '1100100'


def test_c11_r1():
    # [R1/normal] Número 100 em base 3 resulta em '10201'
    assert change_base(100, 3) == '10201'


def test_c12_r1():
    # [R1/normal] Número 255 em base 8 resulta em '377'
    assert change_base(255, 8) == '377'


def test_c13_r1():
    # [R1/normal] Número 8 em base 8 resulta em '10' (dígito de valor igual à base não existe)
    assert change_base(8, 8) == '10'


def test_c14_r1():
    # [R1/normal] Número 81 em base 9 resulta em '100'
    assert change_base(81, 9) == '100'


def test_c15_r1():
    # [R1/normal] Número 1000 em base 9 resulta em '1331'
    assert change_base(1000, 9) == '1331'


def test_c16_r1():
    # [R1/fronteira] Base 2 (menor base válida) com número 2 resulta em '10'
    assert change_base(2, 2) == '10'


def test_c17_r1():
    # [R1/fronteira] Base 9 (maior base de um dígito) com número 8 resulta em '8'
    assert change_base(8, 9) == '8'


def test_c18_r1():
    # [R1/fronteira] Base 9 com número 9 resulta em '10', logo o limite superior de base não altera a regra de conversão
    assert change_base(9, 9) == '10'


def test_c19_r1():
    # [R1/normal] Número 16 em base 4 resulta em '100'
    assert change_base(16, 4) == '100'


def test_c20_r1():
    # [R1/normal] Número 26 em base 5 resulta em '101'
    assert change_base(26, 5) == '101'


def test_c21_r1():
    # [R1/normal] Número 1024 em base 2 resulta em '10000000000'
    assert change_base(1024, 2) == '10000000000'


def test_c22_r1():
    # [R1/normal] Retorno é do tipo str
    assert change_base(7, 2) == '111'
