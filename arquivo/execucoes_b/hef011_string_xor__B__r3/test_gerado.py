"""Testes gerados pela condição B (agente) para hef011_string_xor."""

import math

import pytest

from alvo import string_xor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: XOR bit a bit de '010' e '110' resulta em '100'
    assert string_xor('010', '110') == '100'


def test_c2_r1():
    # [R1/normal] XOR de duas strings idênticas resulta em zeros de mesmo tamanho
    assert string_xor('1111', '1111') == '0000'


def test_c3_r1():
    # [R1/normal] XOR de uma string com zeros devolve a própria string
    assert string_xor('1011', '0000') == '1011'


def test_c4_r1():
    # [R1/normal] XOR com todos os bits invertidos resulta em uma string só de uns
    assert string_xor('1010', '0101') == '1111'


def test_c5_r1():
    # [R1/fronteira] Entradas de um único bit: 0 XOR 1 resulta em 1
    assert string_xor('0', '1') == '1'


def test_c6_r1():
    # [R1/fronteira] Entradas de um único bit: 1 XOR 1 resulta em 0
    assert string_xor('1', '1') == '0'


def test_c7_r1():
    # [R1/fronteira] Entradas de um único bit: 0 XOR 0 resulta em 0
    assert string_xor('0', '0') == '0'


def test_c8_r1():
    # [R1/normal] Strings longas de mesmo tamanho são processadas bit a bit
    assert string_xor('1100110011001100', '1010101010101010') == '0110011001100110'


def test_c9_r1():
    # [R1/normal] Resultado do XOR é comutativo: troca dos operandos produz o mesmo resultado
    assert string_xor('110', '010') == '100'
