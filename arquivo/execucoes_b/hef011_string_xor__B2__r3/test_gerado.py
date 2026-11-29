"""Testes gerados pela condição B2 (agente v2) para hef011_string_xor."""

import math

import pytest

from alvo import string_xor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: XOR bit a bit de '010' e '110' resulta em '100'
    assert string_xor('010', '110') == '100'


def test_c2_r1():
    # [R1/normal] Strings idênticas produzem XOR zero em todos os bits
    assert string_xor('1111', '1111') == '0000'


def test_c3_r1():
    # [R1/normal] XOR de string com zeros devolve a própria string
    assert string_xor('1011', '0000') == '1011'


def test_c4_r1():
    # [R1/normal] XOR de zeros com zeros devolve zeros
    assert string_xor('0000', '0000') == '0000'


def test_c5_r1():
    # [R1/normal] XOR de todos os bits 1 contra 0 devolve todos os bits 1
    assert string_xor('1111', '0000') == '1111'


def test_c6_r1():
    # [R1/normal] XOR de string com todos os bits 1 inverte os bits
    assert string_xor('1010', '1111') == '0101'


def test_c7_r1():
    # [R1/normal] Exemplo com bits alternados
    assert string_xor('0101', '1010') == '1111'


def test_c8_r1():
    # [R1/normal] XOR é comutativo: ordem dos argumentos inverte o mesmo resultado
    assert string_xor('110', '011') == '101'


def test_c9_r1():
    # [R1/normal] Comutatividade: segunda ordem do caso C8
    assert string_xor('011', '110') == '101'


def test_c10_r1():
    # [R1/normal] Caso de um único bit igual a 0 contra 1
    assert string_xor('0', '1') == '1'


def test_c11_r1():
    # [R1/normal] Caso de um único bit igual a 1 contra 1
    assert string_xor('1', '1') == '0'


def test_c12_r1():
    # [R1/normal] Caso de um único bit igual a 0 contra 0
    assert string_xor('0', '0') == '0'


def test_c13_r1():
    # [R1/normal] Strings longas com padrão misto
    assert string_xor('11001100', '10101010') == '01100110'


def test_c14_r1():
    # [R1/normal] Preserva zeros à esquerda no resultado
    assert string_xor('0011', '0010') == '0001'


def test_c15_r1():
    # [R1/normal] Preserva zeros à esquerda quando ambos começam com zero
    assert string_xor('0100', '0001') == '0101'


def test_c16_r1():
    # [R1/normal] Resultado tem o mesmo comprimento das entradas de mesmo tamanho
    assert string_xor('1100101', '0011010') == '1111111'


def test_c17_r1():
    # [R1/fronteira] Limite de comprimento: entradas vazias produzem string vazia
    assert string_xor('', '') == ''


def test_c18_r1():
    # [R1/fronteira] Limite inferior de comprimento: strings de um caractere
    assert string_xor('1', '0') == '1'


def test_c19_r1():
    # [R1/fronteira] Limite de comprimento: entradas vazias contra string não vazia não é coberto pela regra
    with pytest.raises(ValueError):
        string_xor('', '101')


def test_c20_r1():
    # [R1/invalida] Caractere fora de {0,1} em a deve ser rejeitado
    with pytest.raises(ValueError):
        string_xor('012', '110')


def test_c21_r1():
    # [R1/invalida] Caractere fora de {0,1} em b deve ser rejeitado
    with pytest.raises(ValueError):
        string_xor('010', '12a')


def test_c22_r1():
    # [R1/invalida] Argumento a não string deve ser rejeitado
    with pytest.raises(TypeError):
        string_xor(10, '110')


def test_c23_r1():
    # [R1/invalida] Argumento b não string deve ser rejeitado
    with pytest.raises(TypeError):
        string_xor('010', None)
