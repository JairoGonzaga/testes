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
    # [R1/normal] XOR com string composta apenas de zeros preserva a outra string
    assert string_xor('1011', '0000') == '1011'


def test_c4_r1():
    # [R1/normal] XOR de string com todos os bits 1 inverte todos os bits
    assert string_xor('1010', '1111') == '0101'


def test_c5_r1():
    # [R1/normal] XOR de '1' com '0' resulta em '1' (valor mínimo de bit único)
    assert string_xor('1', '0') == '1'


def test_c6_r1():
    # [R1/normal] XOR de '1' com '1' resulta em '0' (valor mínimo de bit único)
    assert string_xor('1', '1') == '0'


def test_c7_r1():
    # [R1/fronteira] Entradas vazias resultam em string vazia
    assert string_xor('', '') == ''


def test_c8_r1():
    # [R1/fronteira] Strings longas de mesmo tamanho são processadas corretamente
    assert string_xor('10101010101010101010', '01010101010101010101') == '11111111111111111111'


def test_c9_r1():
    # [R1/invalida] Caractere diferente de 0 e 1 em 'a' não é aceito como entrada válida
    with pytest.raises(ValueError):
        string_xor('012', '110')


def test_c10_r1():
    # [R1/invalida] Caractere diferente de 0 e 1 em 'b' não é aceito como entrada válida
    with pytest.raises(ValueError):
        string_xor('010', '1a0')
