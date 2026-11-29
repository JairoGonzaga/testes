"""Testes gerados pela condição B2 (agente v2) para hef011_string_xor."""

import math

import pytest

from alvo import string_xor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: XOR bit a bit de '010' e '110' resulta em '100'
    assert string_xor('010', '110') == '100'


def test_c2_r1():
    # [R1/normal] Dois zeros resultam em zero em cada posição
    assert string_xor('0000', '0000') == '0000'


def test_c3_r1():
    # [R1/normal] Dois uns resultam em zero em cada posição
    assert string_xor('1111', '1111') == '0000'


def test_c4_r1():
    # [R1/normal] Um com zero resulta em um, e zero com um resulta em um
    assert string_xor('1010', '0101') == '1111'


def test_c5_r1():
    # [R1/normal] XOR de uma string com ela mesma resulta em zeros
    assert string_xor('101101', '101101') == '000000'


def test_c6_r1():
    # [R1/normal] XOR com string composta só de zeros devolve a outra string inalterada
    assert string_xor('1011', '0000') == '1011'


def test_c7_r1():
    # [R1/normal] XOR com string composta só de uns inverte todos os bits
    assert string_xor('1011', '1111') == '0100'


def test_c8_r1():
    # [R1/normal] Comutatividade: a XOR b é igual a b XOR a
    assert string_xor('110010', '011101') == '101111'


def test_c9_r1():
    # [R1/normal] Ordem invertida dos mesmos operandos do caso C8 produz o mesmo resultado
    assert string_xor('011101', '110010') == '101111'


def test_c10_r1():
    # [R1/normal] Caso com um único bit, ambos zero
    assert string_xor('0', '0') == '0'


def test_c11_r1():
    # [R1/normal] Caso com um único bit, um e zero
    assert string_xor('1', '0') == '1'


def test_c12_r1():
    # [R1/normal] Caso com um único bit, um e um
    assert string_xor('1', '1') == '0'


def test_c13_r1():
    # [R1/normal] Strings de tamanhos iguais com bits alternados mantêm o padrão da posição
    assert string_xor('10101010', '11110000') == '01011010'


def test_c14_r1():
    # [R1/normal] Resultado preserva zeros à esquerda quando as entradas têm zeros à esquerda
    assert string_xor('0011', '0001') == '0010'


def test_c15_r1():
    # [R1/normal] Resultado tem o mesmo comprimento das entradas de tamanho igual
    assert string_xor('000111000', '111000111') == '111111111'


def test_c16_r1():
    # [R1/normal] Cadeia longa de bits alternados com padrão complementar
    assert string_xor('0101010101010101', '1010101010101010') == '1111111111111111'


def test_c17_r1():
    # [R1/fronteira] Entradas de tamanho zero: a string vazia XOR a string vazia
    assert string_xor('', '') == ''


def test_c18_r1():
    # [R1/fronteira] Limite de tamanho 1 com resultado zero
    assert string_xor('1', '1') == '0'


def test_c19_r1():
    # [R1/fronteira] Limite de tamanho 1 com resultado um
    assert string_xor('0', '1') == '1'


def test_c20_r1():
    # [R1/invalida] Caractere fora do conjunto {0,1} na primeira entrada não é tratado pelas regras de XOR binário; a regra só define entradas compostas de 1s e 0s
    with pytest.raises(ValueError):
        string_xor('012', '110')


def test_c21_r1():
    # [R1/invalida] Caractere fora do conjunto {0,1} na segunda entrada
    with pytest.raises(ValueError):
        string_xor('010', '120')


def test_c22_r1():
    # [R1/invalida] Entradas com letras não formam bits binários válidos
    with pytest.raises(ValueError):
        string_xor('abc', '101')
