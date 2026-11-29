"""Testes gerados pela condição B (agente) para hef079_decimal_to_binary."""

import math

import pytest

from alvo import decimal_to_binary


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 em binário é 1111, com prefixo e sufixo 'db'
    assert decimal_to_binary(15) == 'db1111db'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 32 em binário é 100000, com prefixo e sufixo 'db'
    assert decimal_to_binary(32) == 'db100000db'


def test_c3_r1():
    # [R1/fronteira] Zero deve ser representado como '0' entre os delimitadores
    assert decimal_to_binary(0) == 'db0db'


def test_c4_r1():
    # [R1/fronteira] Menor número positivo: 1 em binário é '1'
    assert decimal_to_binary(1) == 'db1db'


def test_c5_r1():
    # [R1/normal] Potência de dois: 2 em binário é '10'
    assert decimal_to_binary(2) == 'db10db'


def test_c6_r1():
    # [R1/normal] Número com todos os bits em 1: 7 é '111'
    assert decimal_to_binary(7) == 'db111db'


def test_c7_r1():
    # [R1/normal] Valor maior que um byte: 255 é '11111111'
    assert decimal_to_binary(255) == 'db11111111db'


def test_c8_r1():
    # [R1/normal] Valor 10 em binário é '1010'
    assert decimal_to_binary(10) == 'db1010db'


def test_c9_r1():
    # [R1/normal] Grande valor inteiro é convertido sem perda de precisão
    assert decimal_to_binary(2**40) == 'db' + '1' + '0'*40 + 'db'
