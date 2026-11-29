"""Testes gerados pela condição B (agente) para hef011_string_xor."""

import math

import pytest

from alvo import string_xor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: XOR bit a bit de '010' e '110' resulta em '100'
    assert string_xor('010', '110') == '100'


def test_c2_r1():
    # [R1/normal] XOR de duas strings idênticas resulta em zeros de mesmo comprimento
    assert string_xor('1011', '1011') == '0000'


def test_c3_r1():
    # [R1/normal] XOR com string composta apenas por zeros mantém a outra string inalterada
    assert string_xor('1101', '0000') == '1101'


def test_c4_r1():
    # [R1/normal] XOR com string composta apenas por uns inverte todos os bits da outra
    assert string_xor('1010', '1111') == '0101'


def test_c5_r1():
    # [R1/normal] XOR é comutativo: a^b e b^a produzem o mesmo resultado
    assert string_xor('1100', '1010') == '0110'


def test_c6_r1():
    # [R1/fronteira] Entradas de um único bit, caso 0 XOR 1
    assert string_xor('0', '1') == '1'


def test_c7_r1():
    # [R1/fronteira] Entradas de um único bit, caso 1 XOR 1
    assert string_xor('1', '1') == '0'


def test_c8_r1():
    # [R1/fronteira] Entradas vazias resultam em string vazia
    assert string_xor('', '') == ''
