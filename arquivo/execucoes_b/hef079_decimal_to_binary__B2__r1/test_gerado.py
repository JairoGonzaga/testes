"""Testes gerados pela condição B2 (agente v2) para hef079_decimal_to_binary."""

import math

import pytest

from alvo import decimal_to_binary


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 deve virar 'db1111db'
    assert decimal_to_binary(15) == 'db1111db'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 32 deve virar 'db100000db'
    assert decimal_to_binary(32) == 'db100000db'


def test_c3_r1():
    # [R1/normal] Zero converte para '0' entre os prefixos/sufixos 'db'
    assert decimal_to_binary(0) == 'db0db'


def test_c4_r1():
    # [R1/normal] Menor número positivo, 1, em binário é '1'
    assert decimal_to_binary(1) == 'db1db'


def test_c5_r1():
    # [R1/normal] 2 em binário é '10'
    assert decimal_to_binary(2) == 'db10db'


def test_c6_r1():
    # [R1/normal] 3 em binário é '11'
    assert decimal_to_binary(3) == 'db11db'


def test_c7_r1():
    # [R1/normal] 4 em binário é '100'
    assert decimal_to_binary(4) == 'db100db'


def test_c8_r1():
    # [R1/normal] 7 em binário é '111' (todos os bits em 1)
    assert decimal_to_binary(7) == 'db111db'


def test_c9_r1():
    # [R1/normal] 8 em binário é '1000'
    assert decimal_to_binary(8) == 'db1000db'


def test_c10_r1():
    # [R1/normal] 10 em binário é '1010'
    assert decimal_to_binary(10) == 'db1010db'


def test_c11_r1():
    # [R1/normal] 16 em binário é '10000'
    assert decimal_to_binary(16) == 'db10000db'


def test_c12_r1():
    # [R1/normal] 31 em binário é '11111' (cinco bits em 1)
    assert decimal_to_binary(31) == 'db11111db'


def test_c13_r1():
    # [R1/normal] 33 em binário é '100001'
    assert decimal_to_binary(33) == 'db100001db'


def test_c14_r1():
    # [R1/normal] 64 em binário é '1000000'
    assert decimal_to_binary(64) == 'db1000000db'


def test_c15_r1():
    # [R1/normal] 100 em binário é '1100100'
    assert decimal_to_binary(100) == 'db1100100db'


def test_c16_r1():
    # [R1/normal] 255 em binário é '11111111' (oito bits em 1)
    assert decimal_to_binary(255) == 'db11111111db'


def test_c17_r1():
    # [R1/normal] 256 em binário é '100000000'
    assert decimal_to_binary(256) == 'db100000000db'


def test_c18_r1():
    # [R1/normal] 1023 em binário é '1111111111' (dez bits em 1)
    assert decimal_to_binary(1023) == 'db1111111111db'


def test_c19_r1():
    # [R1/normal] 1024 em binário é '10000000000'
    assert decimal_to_binary(1024) == 'db10000000000db'


def test_c20_r1():
    # [R1/normal] Número grande 10**18 deve ser convertido corretamente (representação binária com prefixo/sufixo 'db')
    assert decimal_to_binary(10**18) == 'db110111100000101101101011001110100111011001000000000000000000db'


def test_c21_r1():
    # [R1/normal] Saída contém apenas '0', '1' e o prefixo/sufixo 'db' (caso 12 = '1100')
    assert decimal_to_binary(12) == 'db1100db'
