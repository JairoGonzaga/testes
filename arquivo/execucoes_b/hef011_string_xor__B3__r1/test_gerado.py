"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef011_string_xor."""

import math

import pytest

from alvo import string_xor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: XOR bit a bit de '010' e '110' resulta em '100'
    r = string_xor('010', '110')
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c2_r1():
    # [R1/normal] Duas strings idênticas de um bit: XOR de '1' com '1'
    r = string_xor('1', '1')
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c3_r1():
    # [R1/normal] Um bit zero e um bit um: XOR de '0' com '1'
    r = string_xor('0', '1')
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c4_r1():
    # [R1/normal] Ambos os bits zero: XOR de '0' com '0'
    r = string_xor('0', '0')
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c5_r1():
    # [R1/normal] Strings de mesmo tamanho com todos os bits diferentes
    r = string_xor('1111', '0000')
    assert type(r).__name__ == 'str'
    assert r == '1111'


def test_c6_r1():
    # [R1/normal] Strings de mesmo tamanho iguais resultam em zeros
    r = string_xor('1011', '1011')
    assert type(r).__name__ == 'str'
    assert r == '0000'


def test_c7_r1():
    # [R1/normal] XOR com a string de todos os zeros mantém a outra string
    r = string_xor('1010', '0000')
    assert type(r).__name__ == 'str'
    assert r == '1010'


def test_c8_r1():
    # [R1/normal] Padrão alternado de bits com outro padrão alternado
    r = string_xor('0101', '1010')
    assert type(r).__name__ == 'str'
    assert r == '1111'


def test_c9_r1():
    # [R1/normal] Strings de 8 bits com resultado misto
    r = string_xor('11001010', '10101100')
    assert type(r).__name__ == 'str'
    assert r == '01100110'


def test_c10_r1():
    # [R1/normal] Strings mais longas com um único bit diferente
    r = string_xor('100000', '100001')
    assert type(r).__name__ == 'str'
    assert r == '000001'


def test_c11_r1():
    # [R1/normal] Comutatividade: inverter a ordem dos argumentos do exemplo
    r = string_xor('110', '010')
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c12_r1():
    # [R1/normal] Comprimento de 3 bits com todos os bits iguais a um
    r = string_xor('111', '111')
    assert type(r).__name__ == 'str'
    assert r == '000'


def test_c13_r1():
    # [R1/fronteira] Limite inferior: strings vazias produzem string vazia
    r = string_xor('', '')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Limite de tamanho: uma string vazia e uma não vazia exigem tratamento de comprimento
    r = string_xor('', '1')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c15_r1():
    # [R1/fronteira] Limite de tamanho: string não vazia contra string vazia (ordem invertida)
    r = string_xor('101', '')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c16_r1():
    # [R1/fronteira] Limite de comprimento: um bit de cada lado com valores diferentes
    r = string_xor('1', '0')
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c17_r1():
    # [R1/fronteira] Limite de comprimento: strings de 2 bits com valores distintos
    r = string_xor('10', '01')
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c19_r1():
    # [R1/invalida] Entrada com caractere fora do domínio binário na primeira string
    r = string_xor('012', '101')
    assert type(r).__name__ == 'str'
    assert r == '111'


def test_c20_r1():
    # [R1/invalida] Entrada com letra fora do domínio binário na segunda string
    r = string_xor('101', '1a0')
    assert type(r).__name__ == 'str'
    assert r == '011'
