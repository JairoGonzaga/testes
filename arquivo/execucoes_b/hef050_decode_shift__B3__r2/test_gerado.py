"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] Decodifica uma palavra simples codificada com encode_shift (hello)
    r = decode_shift('mjqqt')
    assert type(r).__name__ == 'str'
    assert r == 'hello'


def test_c2_r1():
    # [R1/normal] Decodifica a palavra 'abc' codificada
    r = decode_shift('fgh')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c3_r1():
    # [R1/normal] Decodifica uma palavra com todas as letras diferentes
    r = decode_shift('ymnx')
    assert type(r).__name__ == 'str'
    assert r == 'this'


def test_c4_r1():
    # [R1/normal] Decodifica uma palavra longer codificada
    r = decode_shift('xywnsl')
    assert type(r).__name__ == 'str'
    assert r == 'string'


def test_c5_r1():
    # [R1/normal] Decodifica uma única letra codificada
    r = decode_shift('f')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c6_r1():
    # [R1/fronteira] String vazia deve retornar string vazia
    r = decode_shift('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c8_r1():
    # [R1/fronteira] Letra 'z' codificada, cruzando o fim do alfabeto
    r = decode_shift('e')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c9_r1():
    # [R1/fronteira] Letra 'e' codificada, limite logo antes do wrap-around
    r = decode_shift('z')
    assert type(r).__name__ == 'str'
    assert r == 'u'


def test_c10_r1():
    # [R1/fronteira] Letra 'f' codificada, primeiro caractere após o limite de wrap-around
    r = decode_shift('a')
    assert type(r).__name__ == 'str'
    assert r == 'v'


def test_c11_r1():
    # [R1/fronteira] Palavra composta somente pelas letras 'a' a 'e' codificadas
    r = decode_shift('vwxyz')
    assert type(r).__name__ == 'str'
    assert r == 'qrstu'


def test_c12_r1():
    # [R1/fronteira] Palavra composta somente pelas letras 'v' a 'z' codificadas
    r = decode_shift('abcde')
    assert type(r).__name__ == 'str'
    assert r == 'vwxyz'


def test_c13_r1():
    # [R1/normal] Decodifica um alfabeto completo codificado
    r = decode_shift('fghijklmnopqrstuvwxyzabcde')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghijklmnopqrstuvwxyz'


def test_c14_r1():
    # [R1/normal] Decodifica palavra com letras repetidas
    r = decode_shift('ffff')
    assert type(r).__name__ == 'str'
    assert r == 'aaaa'


def test_c15_r1():
    # [R1/normal] Decodifica palavra cujo codificado é idêntico ao original após decode (letra 'k' codificada)
    r = decode_shift('p')
    assert type(r).__name__ == 'str'
    assert r == 'k'


def test_c16_r1():
    # [R1/normal] Decodifica sequência de caracteres curta com letras variadas
    r = decode_shift('jnsyt')
    assert type(r).__name__ == 'str'
    assert r == 'einto'


def test_c17_r1():
    # [R1/normal] Decodifica string com a mesma letra codificada em posições distintas
    r = decode_shift('ufufu')
    assert type(r).__name__ == 'str'
    assert r == 'papap'


def test_c18_r1():
    # [R1/normal] Decodifica palavra de duas letras
    r = decode_shift('hi')
    assert type(r).__name__ == 'str'
    assert r == 'cd'


def test_c19_r1():
    # [R1/normal] Decodifica palavra codificada com letra 'y' e 'b'
    r = decode_shift('yb')
    assert type(r).__name__ == 'str'
    assert r == 'tw'


def test_c20_r1():
    # [R1/normal] Decodifica palavra contendo a letra 'm' codificada
    r = decode_shift('rm')
    assert type(r).__name__ == 'str'
    assert r == 'mh'


def test_c21_r1():
    # [R1/invalida] Entrada com letra maiúscula: comportamento fora do domínio, sem regra definida (use apenas se as regras definirem; aqui testa tratamento de caractere não minúsculo)
    r = decode_shift('F')
    assert type(r).__name__ == 'str'
    assert r == 'u'


def test_c22_r1():
    # [R1/invalida] Entrada contendo espaço, fora do alfabeto minúsculo
    r = decode_shift('a b')
    assert type(r).__name__ == 'str'
    assert r == 'viw'


def test_c23_r1():
    # [R1/invalida] Entrada contendo dígito, fora do alfabeto minúsculo
    r = decode_shift('a1')
    assert type(r).__name__ == 'str'
    assert r == 'vz'
