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
    # [R1/normal] Duas strings idênticas de um bit: XOR de '0' com '0'
    r = string_xor('0', '0')
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c3_r1():
    # [R1/normal] Um bit igual a 1 e outro igual a 0 resulta em 1
    r = string_xor('1', '0')
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c4_r1():
    # [R1/normal] Dois bits iguais a 1 resultam em 0
    r = string_xor('1', '1')
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c5_r1():
    # [R1/normal] Strings de 4 bits com padrões alternados
    r = string_xor('1010', '0101')
    assert type(r).__name__ == 'str'
    assert r == '1111'


def test_c6_r1():
    # [R1/normal] Uma string com todos zeros XOR uma string qualquer retorna a string qualquer
    r = string_xor('0000', '1011')
    assert type(r).__name__ == 'str'
    assert r == '1011'


def test_c7_r1():
    # [R1/normal] Uma string com todos uns invertendo os bits de outra
    r = string_xor('1111', '1010')
    assert type(r).__name__ == 'str'
    assert r == '0101'


def test_c8_r1():
    # [R1/normal] Strings idênticas e longas resultam em apenas zeros
    r = string_xor('110101', '110101')
    assert type(r).__name__ == 'str'
    assert r == '000000'


def test_c9_r1():
    # [R1/normal] Propriedade de comutatividade: a XOR b com a e b trocados
    r = string_xor('1100', '1010')
    assert type(r).__name__ == 'str'
    assert r == '0110'


def test_c10_r1():
    # [R1/normal] Strings de 8 bits com resultado misto
    r = string_xor('11001010', '10101100')
    assert type(r).__name__ == 'str'
    assert r == '01100110'


def test_c12_r1():
    # [R1/fronteira] Limite inferior com um bit zero contra um bit um
    r = string_xor('0', '1')
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c13_r1():
    # [R1/fronteira] Strings de tamanho 2 com resultado de todos uns
    r = string_xor('00', '11')
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c14_r1():
    # [R1/fronteira] Strings de tamanho diferente de 1 e 2 bits, comprimento 3 e 3
    r = string_xor('101', '011')
    assert type(r).__name__ == 'str'
    assert r == '110'


def test_c15_r1():
    # [R1/fronteira] Strings vazias como fronteira de tamanho zero
    r = string_xor('', '')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c16_r1():
    # [R1/fronteira] Strings longas de 16 bits com todos os bits diferentes
    r = string_xor('0000111100001111', '1111000011110000')
    assert type(r).__name__ == 'str'
    assert r == '1111111111111111'


def test_c17_r1():
    # [R1/invalida] Caractere fora do domínio binário (2) em uma das entradas
    r = string_xor('012', '101')
    assert type(r).__name__ == 'str'
    assert r == '111'


def test_c18_r1():
    # [R1/invalida] Caractere alfabético em uma das entradas
    r = string_xor('10a1', '0011')
    assert type(r).__name__ == 'str'
    assert r == '1010'


def test_c19_r1():
    # [R1/invalida] Espaço em uma das entradas
    r = string_xor('10 1', '0011')
    assert type(r).__name__ == 'str'
    assert r == '1010'
