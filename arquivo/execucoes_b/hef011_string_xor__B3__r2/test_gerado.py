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
    # [R1/normal] Duas strings idênticas de um único bit '0' (XOR dá '0')
    r = string_xor('0', '0')
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c3_r1():
    # [R1/normal] Um bit '1' XOR um bit '1' resulta em '0'
    r = string_xor('1', '1')
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c4_r1():
    # [R1/normal] Um bit '0' XOR um bit '1' resulta em '1'
    r = string_xor('0', '1')
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c5_r1():
    # [R1/normal] Um bit '1' XOR um bit '0' resulta em '1' (simetria)
    r = string_xor('1', '0')
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c6_r1():
    # [R1/normal] Strings de 4 bits com todos os bits diferentes entre si
    r = string_xor('0000', '1111')
    assert type(r).__name__ == 'str'
    assert r == '1111'


def test_c7_r1():
    # [R1/normal] Strings de 4 bits idênticas resultam em todos zeros
    r = string_xor('1010', '1010')
    assert type(r).__name__ == 'str'
    assert r == '0000'


def test_c8_r1():
    # [R1/normal] XOR com string composta somente de zeros preserva a outra string
    r = string_xor('1011', '0000')
    assert type(r).__name__ == 'str'
    assert r == '1011'


def test_c9_r1():
    # [R1/normal] Padrão alternado '1010' XOR '0101' resulta em todos uns
    r = string_xor('1010', '0101')
    assert type(r).__name__ == 'str'
    assert r == '1111'


def test_c10_r1():
    # [R1/normal] Strings de 8 bits com padrão misto
    r = string_xor('11001010', '10101100')
    assert type(r).__name__ == 'str'
    assert r == '01100110'


def test_c11_r1():
    # [R1/normal] Resultado do XOR deve ser string (tipo de retorno), verificando um caso simples '1100' XOR '1010'
    r = string_xor('1100', '1010')
    assert type(r).__name__ == 'str'
    assert r == '0110'


def test_c13_r1():
    # [R1/fronteira] Strings de 2 caracteres com ambos os bits iguais a 1
    r = string_xor('11', '11')
    assert type(r).__name__ == 'str'
    assert r == '00'


def test_c14_r1():
    # [R1/fronteira] Strings de tamanho 3 com um único bit diferente
    r = string_xor('111', '110')
    assert type(r).__name__ == 'str'
    assert r == '001'


def test_c15_r1():
    # [R1/fronteira] Strings longas de 16 bits com XOR de padrões complementares
    r = string_xor('1111000011110000', '0000111100001111')
    assert type(r).__name__ == 'str'
    assert r == '1111111111111111'


def test_c16_r1():
    # [R1/fronteira] Strings de tamanho 5 com início e fim diferentes
    r = string_xor('10001', '01110')
    assert type(r).__name__ == 'str'
    assert r == '11111'


def test_c17_r1():
    # [R1/normal] Comutatividade: XOR de '110' com '010' (inverso de C1)
    r = string_xor('110', '010')
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c19_r1():
    # [R1/normal] Strings com um bit em comum na posição final
    r = string_xor('1001', '0011')
    assert type(r).__name__ == 'str'
    assert r == '1010'


def test_c20_r1():
    # [R1/normal] Strings de 6 bits com todos os bits iguais a 1 e 0 alternados
    r = string_xor('111111', '101010')
    assert type(r).__name__ == 'str'
    assert r == '010101'


def test_c21_r1():
    # [R1/normal] Strings de 3 bits quaisquer para verificar bit a bit
    r = string_xor('101', '011')
    assert type(r).__name__ == 'str'
    assert r == '110'


def test_c22_r1():
    # [R1/normal] Strings de 4 bits com apenas o primeiro bit diferente
    r = string_xor('1000', '0000')
    assert type(r).__name__ == 'str'
    assert r == '1000'
