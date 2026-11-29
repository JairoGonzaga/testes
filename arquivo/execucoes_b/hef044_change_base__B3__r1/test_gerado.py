"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef044_change_base."""

import math

import pytest

from alvo import change_base


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 na base 3 resulta em '22'
    r = change_base(8, 3)
    assert type(r).__name__ == 'str'
    assert r == '22'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 8 na base 2 resulta em '1000'
    r = change_base(8, 2)
    assert type(r).__name__ == 'str'
    assert r == '1000'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 7 na base 2 resulta em '111'
    r = change_base(7, 2)
    assert type(r).__name__ == 'str'
    assert r == '111'


def test_c4_r1():
    # [R1/fronteira] Número zero convertido para base 2
    r = change_base(0, 2)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c5_r1():
    # [R1/fronteira] Número 1 convertido para base 2 (menor valor positivo)
    r = change_base(1, 2)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c6_r1():
    # [R1/fronteira] Número 1 convertido para base 3
    r = change_base(1, 3)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c7_r1():
    # [R1/fronteira] Número zero convertido para base 9 (limite superior das bases de um dígito)
    r = change_base(0, 9)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c8_r1():
    # [R1/fronteira] Número 8 convertido para base 9 (limite superior das bases)
    r = change_base(8, 9)
    assert type(r).__name__ == 'str'
    assert r == '8'


def test_c9_r1():
    # [R1/fronteira] Número 9 convertido para base 9 (deve gerar dois dígitos)
    r = change_base(9, 9)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c10_r1():
    # [R1/fronteira] Número 2 convertido para base 2 (primeira potência de 2 com dois dígitos)
    r = change_base(2, 2)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c11_r1():
    # [R1/fronteira] Número 3 convertido para base 2 (todos os bits em 1 com dois dígitos)
    r = change_base(3, 2)
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c12_r1():
    # [R1/normal] Número 10 convertido para base 2
    r = change_base(10, 2)
    assert type(r).__name__ == 'str'
    assert r == '1010'


def test_c13_r1():
    # [R1/normal] Número 10 convertido para base 3
    r = change_base(10, 3)
    assert type(r).__name__ == 'str'
    assert r == '101'


def test_c14_r1():
    # [R1/normal] Número 15 convertido para base 4
    r = change_base(15, 4)
    assert type(r).__name__ == 'str'
    assert r == '33'


def test_c15_r1():
    # [R1/normal] Número 25 convertido para base 5
    r = change_base(25, 5)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c16_r1():
    # [R1/normal] Número 100 convertido para base 8
    r = change_base(100, 8)
    assert type(r).__name__ == 'str'
    assert r == '144'


def test_c17_r1():
    # [R1/normal] Número 7 convertido para base 7 (resulta em '10')
    r = change_base(7, 7)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c18_r1():
    # [R1/normal] Número 5 convertido para base 6
    r = change_base(5, 6)
    assert type(r).__name__ == 'str'
    assert r == '5'


def test_c19_r1():
    # [R1/normal] Número 42 convertido para base 9
    r = change_base(42, 9)
    assert type(r).__name__ == 'str'
    assert r == '46'


def test_c20_r1():
    # [R1/normal] Número 255 convertido para base 2 (oito bits em 1)
    r = change_base(255, 2)
    assert type(r).__name__ == 'str'
    assert r == '11111111'


def test_c21_r1():
    # [R1/normal] Número 1000 convertido para base 10 (identidade decimal)
    r = change_base(1000, 10)
    assert type(r).__name__ == 'str'
    assert r == '1000'


def test_c22_r1():
    # [R1/normal] Número 12 convertido para base 10 (identidade decimal, valor pequeno)
    r = change_base(12, 10)
    assert type(r).__name__ == 'str'
    assert r == '12'
