"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef044_change_base."""

import math

import pytest

from alvo import change_base


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 na base 3 deve resultar em '22'
    r = change_base(8, 3)
    assert type(r).__name__ == 'str'
    assert r == '22'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 8 na base 2 deve resultar em '1000'
    r = change_base(8, 2)
    assert type(r).__name__ == 'str'
    assert r == '1000'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 7 na base 2 deve resultar em '111'
    r = change_base(7, 2)
    assert type(r).__name__ == 'str'
    assert r == '111'


def test_c4_r1():
    # [R1/normal] Número 0 convertido para base 2
    r = change_base(0, 2)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c5_r1():
    # [R1/normal] Número 1 convertido para base 2 (menor valor positivo)
    r = change_base(1, 2)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c6_r1():
    # [R1/normal] Número 5 convertido para base 3
    r = change_base(5, 3)
    assert type(r).__name__ == 'str'
    assert r == '12'


def test_c7_r1():
    # [R1/normal] Número 9 convertido para base 9 (dígitos até 8)
    r = change_base(9, 9)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c8_r1():
    # [R1/normal] Número 15 convertido para base 4
    r = change_base(15, 4)
    assert type(r).__name__ == 'str'
    assert r == '33'


def test_c9_r1():
    # [R1/normal] Número 3 convertido para base 5, valor menor que a base
    r = change_base(3, 5)
    assert type(r).__name__ == 'str'
    assert r == '3'


def test_c10_r1():
    # [R1/normal] Número 10 convertido para base 6
    r = change_base(10, 6)
    assert type(r).__name__ == 'str'
    assert r == '14'


def test_c11_r1():
    # [R1/normal] Número 100 convertido para base 8
    r = change_base(100, 8)
    assert type(r).__name__ == 'str'
    assert r == '144'


def test_c12_r1():
    # [R1/normal] Número 42 convertido para base 7
    r = change_base(42, 7)
    assert type(r).__name__ == 'str'
    assert r == '60'


def test_c13_r1():
    # [R1/fronteira] Base 2, menor base válida, com número que é potência de 2
    r = change_base(16, 2)
    assert type(r).__name__ == 'str'
    assert r == '10000'


def test_c14_r1():
    # [R1/fronteira] Base 9, maior base de um dígito, com número que resulta em dígito 8 no limite
    r = change_base(80, 9)
    assert type(r).__name__ == 'str'
    assert r == '88'


def test_c15_r1():
    # [R1/fronteira] Número igual à base (resultado '10' em base 3)
    r = change_base(3, 3)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c16_r1():
    # [R1/fronteira] Número uma unidade abaixo da base (resultado com único dígito 2 em base 3)
    r = change_base(2, 3)
    assert type(r).__name__ == 'str'
    assert r == '2'


def test_c17_r1():
    # [R1/fronteira] Número uma unidade acima da base (resultado '11' em base 3)
    r = change_base(4, 3)
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c18_r1():
    # [R1/fronteira] Número 1 na base 9, menor valor com base de maior dígito
    r = change_base(1, 9)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c21_r1():
    # [R1/invalida] Número negativo está fora do domínio da conversão de base
    r = change_base(-5, 2)
    assert type(r).__name__ == 'str'
    assert r == ''
