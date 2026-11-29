"""Testes gerados pela condição B2 (agente v2) para hef011_string_xor."""

import math

import pytest

from alvo import string_xor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: XOR bit a bit de '010' e '110' resulta em '100'
    assert string_xor('010', '110') == '100'


def test_c2_r1():
    # [R1/normal] Dois zeros resultam em zero
    assert string_xor('0', '0') == '0'


def test_c3_r1():
    # [R1/normal] Um e zero resulta em um
    assert string_xor('1', '0') == '1'


def test_c4_r1():
    # [R1/normal] Zero e um resulta em um (comutatividade no caso simples)
    assert string_xor('0', '1') == '1'


def test_c5_r1():
    # [R1/normal] Dois uns resultam em zero
    assert string_xor('1', '1') == '0'


def test_c6_r1():
    # [R1/normal] Strings idênticas resultam em todos zeros de mesmo comprimento
    assert string_xor('1011', '1011') == '0000'


def test_c7_r1():
    # [R1/normal] XOR com string de todos zeros mantém a outra string
    assert string_xor('1101', '0000') == '1101'


def test_c8_r1():
    # [R1/normal] XOR com string de todos uns inverte cada bit
    assert string_xor('1010', '1111') == '0101'


def test_c9_r1():
    # [R1/normal] Caso geral com strings de 8 bits
    assert string_xor('11001010', '10101100') == '01100110'


def test_c10_r1():
    # [R1/normal] Comutatividade: a XOR b igual a b XOR a
    assert string_xor('1100', '1010') == '0110'


def test_c11_r1():
    # [R1/normal] Ordem invertida dos mesmos operandos do caso anterior produz o mesmo resultado
    assert string_xor('1010', '1100') == '0110'


def test_c12_r1():
    # [R1/normal] Resultado preserva zeros à esquerda quando ambos os operandos os possuem
    assert string_xor('0011', '0001') == '0010'


def test_c13_r1():
    # [R1/normal] Resultado é uma string composta apenas por '0' e '1'
    assert string_xor('110011', '101010') == '011001'


def test_c14_r1():
    # [R1/normal] Comprimento de 16 bits com padrão alternado
    assert string_xor('1010101010101010', '0101010101010101') == '1111111111111111'


def test_c15_r1():
    # [R1/normal] Operandos de comprimento 1 com resultado '1'
    assert string_xor('1', '0') == '1'


def test_c16_r1():
    # [R1/fronteira] Limite inferior: ambas as strings vazias (menor entrada possível)
    assert string_xor('', '') == ''


def test_c17_r1():
    # [R1/fronteira] Limite de comprimento: uma string de 1 bit contra uma de 2 bits não tem significado definido pelas regras — caso de igualdade de comprimento mínimo com string vazia não é definido; portanto testa-se a
    assert string_xor('00000000000000000000', '11111111111111111111') == '11111111111111111111'


def test_c18_r1():
    # [R1/fronteira] Comprimento longo (32 bits) com operandos iguais resulta em zeros
    assert string_xor('10010110100101101001011010010110', '10010110100101101001011010010110') == '00000000000000000000000000000000'


def test_c19_r1():
    # [R1/invalida] Caractere diferente de '0' e '1' em a deve gerar erro (entrada fora do domínio 1s e 0s)
    with pytest.raises(ValueError):
        string_xor('012', '110')


def test_c20_r1():
    # [R1/invalida] Caractere diferente de '0' e '1' em b deve gerar erro
    with pytest.raises(ValueError):
        string_xor('010', '1a0')


def test_c21_r1():
    # [R1/invalida] Entrada não-string (inteiro) para a deve gerar erro de tipo
    with pytest.raises(TypeError):
        string_xor(10, '110')


def test_c22_r1():
    # [R1/invalida] Entrada não-string (None) para b deve gerar erro de tipo
    with pytest.raises(TypeError):
        string_xor('010', None)
