"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef079_decimal_to_binary."""

import math

import pytest

from alvo import decimal_to_binary


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 deve virar db1111db
    r = decimal_to_binary(15)
    assert type(r).__name__ == 'str'
    assert r == 'db1111db'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 32 deve virar db100000db
    r = decimal_to_binary(32)
    assert type(r).__name__ == 'str'
    assert r == 'db100000db'


def test_c3_r1():
    # [R1/normal] Zero, menor valor não negativo, representado como 0 em binário
    r = decimal_to_binary(0)
    assert type(r).__name__ == 'str'
    assert r == 'db0db'


def test_c4_r1():
    # [R1/normal] Um, a menor potência de dois, representado como 1
    r = decimal_to_binary(1)
    assert type(r).__name__ == 'str'
    assert r == 'db1db'


def test_c5_r1():
    # [R1/normal] Dois, primeiro valor com dois dígitos binários, 10
    r = decimal_to_binary(2)
    assert type(r).__name__ == 'str'
    assert r == 'db10db'


def test_c6_r1():
    # [R1/normal] Três, 11 em binário, todos os bits ligados com dois dígitos
    r = decimal_to_binary(3)
    assert type(r).__name__ == 'str'
    assert r == 'db11db'


def test_c7_r1():
    # [R1/normal] Sete, todos os bits de três dígitos ligados
    r = decimal_to_binary(7)
    assert type(r).__name__ == 'str'
    assert r == 'db111db'


def test_c8_r1():
    # [R1/normal] Oito, potência de dois com quatro dígitos binários
    r = decimal_to_binary(8)
    assert type(r).__name__ == 'str'
    assert r == 'db1000db'


def test_c9_r1():
    # [R1/normal] Dez, valor intermediário sem padrão trivial
    r = decimal_to_binary(10)
    assert type(r).__name__ == 'str'
    assert r == 'db1010db'


def test_c10_r1():
    # [R1/normal] Cem, valor de tamanho médio para checar conversão multi-dígito
    r = decimal_to_binary(100)
    assert type(r).__name__ == 'str'
    assert r == 'db1100100db'


def test_c12_r1():
    # [R1/fronteira] Limite inferior do bit mais significativo: 4 (100), lado 4
    r = decimal_to_binary(4)
    assert type(r).__name__ == 'str'
    assert r == 'db100db'


def test_c14_r1():
    # [R1/fronteira] Limite de potência de dois: 16 (10000), lado 16
    r = decimal_to_binary(16)
    assert type(r).__name__ == 'str'
    assert r == 'db10000db'


def test_c15_r1():
    # [R1/fronteira] Limite de potência de dois: 31 (11111) versus 32, lado 31
    r = decimal_to_binary(31)
    assert type(r).__name__ == 'str'
    assert r == 'db11111db'


def test_c16_r1():
    # [R1/normal] Valor grande de 1024 (10000000000), verifica comprimento longo com zeros
    r = decimal_to_binary(1024)
    assert type(r).__name__ == 'str'
    assert r == 'db10000000000db'


def test_c17_r1():
    # [R1/normal] Valor 255 (11111111), todos os oito bits ligados
    r = decimal_to_binary(255)
    assert type(r).__name__ == 'str'
    assert r == 'db11111111db'


def test_c18_r1():
    # [R1/normal] Valor 5 (101), verifica zero interno entre bits ligados
    r = decimal_to_binary(5)
    assert type(r).__name__ == 'str'
    assert r == 'db101db'


def test_c19_r1():
    # [R1/normal] Valor 12 (1100), verifica zeros finais
    r = decimal_to_binary(12)
    assert type(r).__name__ == 'str'
    assert r == 'db1100db'


def test_c20_r1():
    # [R1/normal] Entrada passada como keyword, verifica que o parâmetro decimal funciona nomeado
    r = decimal_to_binary(decimal=9)
    assert type(r).__name__ == 'str'
    assert r == 'db1001db'


def test_c21_r1():
    # [R1/invalida] Número negativo está fora do domínio, as regras não definem o resultado
    r = decimal_to_binary(-1)
    assert type(r).__name__ == 'str'
    assert r == 'dbb1db'
