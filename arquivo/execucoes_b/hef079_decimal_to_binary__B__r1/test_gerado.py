"""Testes gerados pela condição B (agente) para hef079_decimal_to_binary."""

import math

import pytest

from alvo import decimal_to_binary


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 em decimal converte para binário 1111 com prefixo e sufixo 'db'
    assert decimal_to_binary(15) == 'db1111db'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 32 em decimal converte para binário 100000 com prefixo e sufixo 'db'
    assert decimal_to_binary(32) == 'db100000db'


def test_c3_r1():
    # [R1/fronteira] Zero é representado como '0' binário, envolvido por 'db'
    assert decimal_to_binary(0) == 'db0db'


def test_c4_r1():
    # [R1/fronteira] O valor 1 em binário é '1', com o formato 'db' nas extremidades
    assert decimal_to_binary(1) == 'db1db'


def test_c5_r1():
    # [R1/normal] Potência de dois (2) gera '10' em binário
    assert decimal_to_binary(2) == 'db10db'


def test_c6_r1():
    # [R1/normal] Valor 7 gera '111' em binário, todos os caracteres são '0' ou '1'
    assert decimal_to_binary(7) == 'db111db'


def test_c7_r1():
    # [R1/normal] Valor 8 gera '1000' em binário
    assert decimal_to_binary(8) == 'db1000db'


def test_c8_r1():
    # [R1/normal] Valor grande 1023 gera '1111111111' em binário
    assert decimal_to_binary(1023) == 'db1111111111db'


def test_c9_r1():
    # [R1/normal] Valor 255 gera oito dígitos '1' em binário
    assert decimal_to_binary(255) == 'db11111111db'
