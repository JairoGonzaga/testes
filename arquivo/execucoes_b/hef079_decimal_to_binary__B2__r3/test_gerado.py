"""Testes gerados pela condição B2 (agente v2) para hef079_decimal_to_binary."""

import math

import pytest

from alvo import decimal_to_binary


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 em binário é 1111, com prefixo e sufixo 'db'
    assert decimal_to_binary(15) == 'db1111db'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 32 em binário é 100000
    assert decimal_to_binary(32) == 'db100000db'


def test_c3_r1():
    # [R1/normal] Zero deve ser representado por '0' entre os delimitadores
    assert decimal_to_binary(0) == 'db0db'


def test_c4_r1():
    # [R1/normal] Um é representado por '1' (menor valor positivo)
    assert decimal_to_binary(1) == 'db1db'


def test_c5_r1():
    # [R1/normal] Dois em binário é 10
    assert decimal_to_binary(2) == 'db10db'


def test_c6_r1():
    # [R1/normal] Três em binário é 11
    assert decimal_to_binary(3) == 'db11db'


def test_c7_r1():
    # [R1/normal] Cinco em binário é 101
    assert decimal_to_binary(5) == 'db101db'


def test_c8_r1():
    # [R1/normal] Dez em binário é 1010
    assert decimal_to_binary(10) == 'db1010db'


def test_c9_r1():
    # [R1/normal] Potência de dois 8 é 1000
    assert decimal_to_binary(8) == 'db1000db'


def test_c10_r1():
    # [R1/normal] 255 é 11111111 (oito bits em 1)
    assert decimal_to_binary(255) == 'db11111111db'


def test_c11_r1():
    # [R1/normal] 256 é 100000000 (primeiro valor com nove bits)
    assert decimal_to_binary(256) == 'db100000000db'


def test_c12_r1():
    # [R1/normal] 100 em binário é 1100100
    assert decimal_to_binary(100) == 'db1100100db'


def test_c13_r1():
    # [R1/normal] 1023 é 1111111111 (dez bits em 1)
    assert decimal_to_binary(1023) == 'db1111111111db'


def test_c14_r1():
    # [R1/fronteira] Limite inferior do intervalo de 2 bits: 1 não tem zeros à esquerda
    assert decimal_to_binary(1) == 'db1db'


def test_c15_r1():
    # [R1/fronteira] Logo abaixo de potência de dois: 7 é 111
    assert decimal_to_binary(7) == 'db111db'


def test_c16_r1():
    # [R1/fronteira] Logo acima de potência de dois: 9 é 1001
    assert decimal_to_binary(9) == 'db1001db'


def test_c17_r1():
    # [R1/fronteira] Limite de 1023 para 1024: 1024 é 10000000000
    assert decimal_to_binary(1024) == 'db10000000000db'


def test_c18_r1():
    # [R1/normal] Número grande 1000000 em binário sem zeros à esquerda
    assert decimal_to_binary(1000000) == 'db11110100001001000000db'


def test_c19_r1():
    # [R1/normal] Caracteres da resposta devem ser somente '0' e '1' entre os delimitadores (21 é 10101)
    assert decimal_to_binary(21) == 'db10101db'


def test_c20_r1():
    # [R1/normal] Número 64 é 1000000 (sete bits)
    assert decimal_to_binary(64) == 'db1000000db'


def test_c21_r1():
    # [R1/normal] Número 12 é 1100
    assert decimal_to_binary(12) == 'db1100db'


def test_c22_r1():
    # [R1/normal] Número 31 é 11111 (cinco bits em 1)
    assert decimal_to_binary(31) == 'db11111db'
