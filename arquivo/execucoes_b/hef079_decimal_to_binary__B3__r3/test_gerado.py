"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef079_decimal_to_binary."""

import math

import pytest

from alvo import decimal_to_binary


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 deve retornar db1111db
    r = decimal_to_binary(15)
    assert type(r).__name__ == 'str'
    assert r == 'db1111db'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 32 deve retornar db100000db
    r = decimal_to_binary(32)
    assert type(r).__name__ == 'str'
    assert r == 'db100000db'


def test_c3_r1():
    # [R1/fronteira] Menor entrada possível, zero, deve produzir o binário '0' envolto por db
    r = decimal_to_binary(0)
    assert type(r).__name__ == 'str'
    assert r == 'db0db'


def test_c4_r1():
    # [R1/fronteira] Valor 1, menor número positivo, deve produzir db1db
    r = decimal_to_binary(1)
    assert type(r).__name__ == 'str'
    assert r == 'db1db'


def test_c5_r1():
    # [R1/normal] Valor 2, primeira potência de dois com dois dígitos binários
    r = decimal_to_binary(2)
    assert type(r).__name__ == 'str'
    assert r == 'db10db'


def test_c6_r1():
    # [R1/fronteira] Valor 3, todos os bits ativos com dois dígitos
    r = decimal_to_binary(3)
    assert type(r).__name__ == 'str'
    assert r == 'db11db'


def test_c7_r1():
    # [R1/fronteira] Valor 7, todos os bits ativos com três dígitos
    r = decimal_to_binary(7)
    assert type(r).__name__ == 'str'
    assert r == 'db111db'


def test_c8_r1():
    # [R1/fronteira] Valor 8, primeira potência de dois com quatro dígitos binários
    r = decimal_to_binary(8)
    assert type(r).__name__ == 'str'
    assert r == 'db1000db'


def test_c9_r1():
    # [R1/fronteira] Valor 255, limite superior de oito bits com todos os bits ativos
    r = decimal_to_binary(255)
    assert type(r).__name__ == 'str'
    assert r == 'db11111111db'


def test_c10_r1():
    # [R1/fronteira] Valor 256, primeira entrada que exige nove dígitos binários
    r = decimal_to_binary(256)
    assert type(r).__name__ == 'str'
    assert r == 'db100000000db'


def test_c11_r1():
    # [R1/normal] Valor 10, verifica conversão de número com bits alternados
    r = decimal_to_binary(10)
    assert type(r).__name__ == 'str'
    assert r == 'db1010db'


def test_c12_r1():
    # [R1/normal] Valor 5, verifica padrão de bits alternados com início em 1
    r = decimal_to_binary(5)
    assert type(r).__name__ == 'str'
    assert r == 'db101db'


def test_c13_r1():
    # [R1/normal] Valor 100, número de tamanho médio para conferir a ordem dos dígitos
    r = decimal_to_binary(100)
    assert type(r).__name__ == 'str'
    assert r == 'db1100100db'


def test_c14_r1():
    # [R1/normal] Valor 1023, dez bits ativos para validar a contagem de dígitos
    r = decimal_to_binary(1023)
    assert type(r).__name__ == 'str'
    assert r == 'db1111111111db'


def test_c15_r1():
    # [R1/normal] Valor 1024, primeira potência de dois com onze dígitos binários
    r = decimal_to_binary(1024)
    assert type(r).__name__ == 'str'
    assert r == 'db10000000000db'


def test_c16_r1():
    # [R1/normal] Valor 6, verifica que zeros internos são preservados
    r = decimal_to_binary(6)
    assert type(r).__name__ == 'str'
    assert r == 'db110db'


def test_c17_r1():
    # [R1/normal] Valor 9, verifica que zeros internos são preservados em número com bits nas pontas
    r = decimal_to_binary(9)
    assert type(r).__name__ == 'str'
    assert r == 'db1001db'


def test_c18_r1():
    # [R1/invalida] Valor negativo, fora do domínio descrito (número natural); regras não definem o resultado
    r = decimal_to_binary(-5)
    assert type(r).__name__ == 'str'
    assert r == 'dbb101db'


def test_c20_r1():
    # [R1/normal] Valor 16, potência de dois com cinco dígitos binários, confere o formato de db em ambas as pontas
    r = decimal_to_binary(16)
    assert type(r).__name__ == 'str'
    assert r == 'db10000db'
