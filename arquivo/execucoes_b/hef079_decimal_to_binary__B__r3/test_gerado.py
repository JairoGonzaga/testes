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
    # [R1/fronteira] Menor número natural, zero, representado como '0' entre os delimitadores
    assert decimal_to_binary(0) == 'db0db'


def test_c4_r1():
    # [R1/fronteira] Menor número positivo, 1, representado como '1' entre os delimitadores
    assert decimal_to_binary(1) == 'db1db'


def test_c5_r1():
    # [R1/normal] Potência de dois (2) gera '10' sem zeros à esquerda
    assert decimal_to_binary(2) == 'db10db'


def test_c6_r1():
    # [R1/normal] Número 8 gera '1000', verificando ausência de zeros à esquerda
    assert decimal_to_binary(8) == 'db1000db'


def test_c7_r1():
    # [R1/normal] Número 7 gera '111', todos os caracteres são '1'
    assert decimal_to_binary(7) == 'db111db'


def test_c8_r1():
    # [R1/normal] Número 255 gera oito dígitos '1' entre os delimitadores
    assert decimal_to_binary(255) == 'db11111111db'


def test_c9_r1():
    # [R1/normal] Número 1024 gera '10000000000' (um '1' seguido de dez '0')
    assert decimal_to_binary(1024) == 'db10000000000db'


def test_c10_r1():
    # [R1/normal] Número grande 10**30 deve retornar a representação binária exata entre os delimitadores, sem perda de precisão
    assert decimal_to_binary(10**30) == 'db1100100010100001111010101100000100010001110100011000000000000000000000000000000db'
