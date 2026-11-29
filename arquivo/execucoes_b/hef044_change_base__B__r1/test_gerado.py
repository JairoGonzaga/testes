"""Testes gerados pela condição B (agente) para hef044_change_base."""

import math

import pytest

from alvo import change_base


def test_c1_r1():
    # [R1/normal] Conversão de 8 para base 3 deve resultar em '22' (exemplo da docstring)
    assert change_base(8, 3) == '22'


def test_c2_r1():
    # [R1/normal] Conversão de 8 para base 2 deve resultar em '1000' (exemplo da docstring)
    assert change_base(8, 2) == '1000'


def test_c3_r1():
    # [R1/normal] Conversão de 7 para base 2 deve resultar em '111' (exemplo da docstring)
    assert change_base(7, 2) == '111'


def test_c4_r1():
    # [R1/fronteira] Número zero convertido para qualquer base deve resultar em '0'
    assert change_base(0, 2) == '0'


def test_c5_r1():
    # [R1/fronteira] Número 1 convertido para base 2 deve resultar em '1'
    assert change_base(1, 2) == '1'


def test_c6_r1():
    # [R1/fronteira] Valor igual à base (10 em base 10) deve resultar em '10'
    assert change_base(9, 9) == '10'


def test_c7_r1():
    # [R1/normal] Número menor que a base permanece com um único dígito (5 em base 8 resulta em '5')
    assert change_base(5, 8) == '5'


def test_c8_r1():
    # [R1/normal] Conversão de 9 para base 3 deve resultar em '100' (uso de potências de 3)
    assert change_base(9, 3) == '100'


def test_c9_r1():
    # [R1/normal] Conversão de 255 para base 2 deve resultar em '11111111'
    assert change_base(255, 2) == '11111111'


def test_c10_r1():
    # [R1/normal] Conversão de 100 para base 8 deve resultar em '144'
    assert change_base(100, 8) == '144'
