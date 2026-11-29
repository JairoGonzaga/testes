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
    # [R1/normal] Zero deve produzir o dígito '0' entre os marcadores
    assert decimal_to_binary(0) == 'db0db'


def test_c4_r1():
    # [R1/normal] Um: menor número positivo, representação '1'
    assert decimal_to_binary(1) == 'db1db'


def test_c5_r1():
    # [R1/normal] Dois: '10' em binário
    assert decimal_to_binary(2) == 'db10db'


def test_c6_r1():
    # [R1/normal] Três: '11' em binário
    assert decimal_to_binary(3) == 'db11db'


def test_c7_r1():
    # [R1/normal] Quatro: '100' em binário
    assert decimal_to_binary(4) == 'db100db'


def test_c8_r1():
    # [R1/normal] Sete: todos os bits 1 com três dígitos
    assert decimal_to_binary(7) == 'db111db'


def test_c9_r1():
    # [R1/normal] Oito: potência de dois, '1000'
    assert decimal_to_binary(8) == 'db1000db'


def test_c10_r1():
    # [R1/normal] Dez: '1010' em binário
    assert decimal_to_binary(10) == 'db1010db'


def test_c11_r1():
    # [R1/normal] Vinte e um: '10101' em binário
    assert decimal_to_binary(21) == 'db10101db'


def test_c12_r1():
    # [R1/normal] Cem: '1100100' em binário
    assert decimal_to_binary(100) == 'db1100100db'


def test_c13_r1():
    # [R1/normal] Duzentos e cinquenta e cinco: oito bits todos 1
    assert decimal_to_binary(255) == 'db11111111db'


def test_c14_r1():
    # [R1/normal] Duzentos e cinquenta e seis: primeiro valor com nove bits
    assert decimal_to_binary(256) == 'db100000000db'


def test_c15_r1():
    # [R1/normal] Mil e vinte e quatro: 2^10 em binário
    assert decimal_to_binary(1024) == 'db10000000000db'


def test_c16_r1():
    # [R1/normal] Grande inteiro: 10^9 em binário
    assert decimal_to_binary(1000000000) == 'db111011100110101100101000000000db'


def test_c17_r1():
    # [R1/fronteira] Limite inferior do intervalo de um dígito: 0 gera apenas '0'
    assert decimal_to_binary(0) == 'db0db'


def test_c18_r1():
    # [R1/fronteira] Limite superior de três dígitos: 7 gera '111'
    assert decimal_to_binary(7) == 'db111db'


def test_c19_r1():
    # [R1/fronteira] Logo acima do limite de três dígitos: 8 gera quatro dígitos
    assert decimal_to_binary(8) == 'db1000db'


def test_c20_r1():
    # [R1/fronteira] Abaixo da potência de dois: 127 gera sete bits todos 1
    assert decimal_to_binary(127) == 'db1111111db'


def test_c21_r1():
    # [R1/fronteira] Potência de dois exata: 128 gera '10000000'
    assert decimal_to_binary(128) == 'db10000000db'


def test_c22_r1():
    # [R1/normal] Valor 1 com prefixo e sufixo sempre presentes
    assert decimal_to_binary(5) == 'db101db'
