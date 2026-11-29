"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef079_decimal_to_binary."""

import math

import pytest

from alvo import decimal_to_binary


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 deve virar 'db1111db'
    r = decimal_to_binary(15)
    assert type(r).__name__ == 'str'
    assert r == 'db1111db'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 32 deve virar 'db100000db'
    r = decimal_to_binary(32)
    assert type(r).__name__ == 'str'
    assert r == 'db100000db'


def test_c3_r1():
    # [R1/fronteira] Menor valor possível, zero: representação binária '0'
    r = decimal_to_binary(0)
    assert type(r).__name__ == 'str'
    assert r == 'db0db'


def test_c4_r1():
    # [R1/fronteira] Valor 1, menor número positivo
    r = decimal_to_binary(1)
    assert type(r).__name__ == 'str'
    assert r == 'db1db'


def test_c5_r1():
    # [R1/normal] Valor 2, primeira potência de dois com mais de um dígito
    r = decimal_to_binary(2)
    assert type(r).__name__ == 'str'
    assert r == 'db10db'


def test_c6_r1():
    # [R1/normal] Valor 3, dígitos binários todos em 1 com dois bits
    r = decimal_to_binary(3)
    assert type(r).__name__ == 'str'
    assert r == 'db11db'


def test_c7_r1():
    # [R1/normal] Valor 4, potência de dois com zeros à direita
    r = decimal_to_binary(4)
    assert type(r).__name__ == 'str'
    assert r == 'db100db'


def test_c8_r1():
    # [R1/normal] Valor 5, mistura de 0 e 1
    r = decimal_to_binary(5)
    assert type(r).__name__ == 'str'
    assert r == 'db101db'


def test_c9_r1():
    # [R1/normal] Valor 7, todos os bits em 1 com três bits
    r = decimal_to_binary(7)
    assert type(r).__name__ == 'str'
    assert r == 'db111db'


def test_c10_r1():
    # [R1/normal] Valor 8, potência de dois com quatro dígitos binários
    r = decimal_to_binary(8)
    assert type(r).__name__ == 'str'
    assert r == 'db1000db'


def test_c11_r1():
    # [R1/fronteira] Valor 16 (um a menos que 17), potência de dois ao limite de cinco bits
    r = decimal_to_binary(16)
    assert type(r).__name__ == 'str'
    assert r == 'db10000db'


def test_c12_r1():
    # [R1/fronteira] Valor 17, logo acima da fronteira de potência de dois
    r = decimal_to_binary(17)
    assert type(r).__name__ == 'str'
    assert r == 'db10001db'


def test_c13_r1():
    # [R1/normal] Valor 10, mistura de bits com zeros internos
    r = decimal_to_binary(10)
    assert type(r).__name__ == 'str'
    assert r == 'db1010db'


def test_c14_r1():
    # [R1/normal] Valor 12, bits finais zerados e bits intermediários
    r = decimal_to_binary(12)
    assert type(r).__name__ == 'str'
    assert r == 'db1100db'


def test_c15_r1():
    # [R1/normal] Valor 31, todos os bits em 1 com cinco bits
    r = decimal_to_binary(31)
    assert type(r).__name__ == 'str'
    assert r == 'db11111db'


def test_c16_r1():
    # [R1/normal] Valor 64, potência de dois com sete dígitos binários
    r = decimal_to_binary(64)
    assert type(r).__name__ == 'str'
    assert r == 'db1000000db'


def test_c17_r1():
    # [R1/normal] Valor 100, número de tamanho moderado com padrão misto
    r = decimal_to_binary(100)
    assert type(r).__name__ == 'str'
    assert r == 'db1100100db'


def test_c18_r1():
    # [R1/normal] Valor 255, todos os bits em 1 com oito bits
    r = decimal_to_binary(255)
    assert type(r).__name__ == 'str'
    assert r == 'db11111111db'


def test_c19_r1():
    # [R1/fronteira] Valor 256, logo acima de 255, exige nove dígitos binários
    r = decimal_to_binary(256)
    assert type(r).__name__ == 'str'
    assert r == 'db100000000db'


def test_c20_r1():
    # [R1/normal] Valor 1023, todos os bits em 1 com dez bits
    r = decimal_to_binary(1023)
    assert type(r).__name__ == 'str'
    assert r == 'db1111111111db'


def test_c21_r1():
    # [R1/normal] Valor 9, mistura de bits com 1 nas extremidades
    r = decimal_to_binary(9)
    assert type(r).__name__ == 'str'
    assert r == 'db1001db'


def test_c22_r1():
    # [R1/normal] Valor 6, representação com zero interno e final
    r = decimal_to_binary(6)
    assert type(r).__name__ == 'str'
    assert r == 'db110db'
