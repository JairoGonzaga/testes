"""Testes gerados pela condição B (agente) para hef044_change_base."""

import math

import pytest

from alvo import change_base


def test_c1_r1():
    # [R1/normal] Conversão do exemplo da docstring: 8 na base 3 resulta em '22'
    assert change_base(8, 3) == '22'


def test_c2_r1():
    # [R1/normal] Conversão do exemplo da docstring: 8 na base 2 resulta em '1000'
    assert change_base(8, 2) == '1000'


def test_c3_r1():
    # [R1/normal] Conversão do exemplo da docstring: 7 na base 2 resulta em '111'
    assert change_base(7, 2) == '111'


def test_c4_r1():
    # [R1/fronteira] Zero convertido para qualquer base menor que 10 resulta em '0'
    assert change_base(0, 2) == '0'


def test_c5_r1():
    # [R1/fronteira] Número menor que a base é representado por um único dígito igual a ele mesmo
    assert change_base(5, 7) == '5'


def test_c6_r1():
    # [R1/fronteira] Número igual à base resulta em '10' (um dígito 1 seguido de zero)
    assert change_base(3, 3) == '10'


def test_c7_r1():
    # [R1/normal] Conversão para base 9, a maior base de um dígito indicada pela regra, de um número maior que a base
    assert change_base(80, 9) == '88'


def test_c8_r1():
    # [R1/normal] Conversão para base 2 de um número com múltiplos bits, verificando a ordem dos dígitos
    assert change_base(10, 2) == '1010'


def test_c9_r1():
    # [R1/normal] Resultado é uma string, não um inteiro
    assert change_base(8, 3) == '22'
