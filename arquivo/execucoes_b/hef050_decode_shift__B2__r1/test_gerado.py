"""Testes gerados pela condição B2 (agente v2) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] decodifica uma palavra simples codificada com encode_shift
    assert decode_shift('ifmmp') == 'ebhhk'


def test_c2_r1():
    # [R1/normal] decodifica 'hello' codificado (encode_shift('hello') == 'mjqqt')
    assert decode_shift('mjqqt') == 'hello'


def test_c3_r1():
    # [R1/normal] decodifica 'abc' codificado
    assert decode_shift('fgh') == 'abc'


def test_c4_r1():
    # [R1/normal] decodifica 'python' codificado
    assert decode_shift('udymts') == 'python'


def test_c5_r1():
    # [R1/normal] decodifica 'zebra' codificado
    assert decode_shift('ejgwf') == 'zebra'


def test_c6_r1():
    # [R1/normal] decodifica 'abcdefghijklmnopqrstuvwxyz' codificado, cobrindo todo o alfabeto
    assert decode_shift('fghijklmnopqrstuvwxyzabcde') == 'abcdefghijklmnopqrstuvwxyz'


def test_c7_r1():
    # [R1/fronteira] letra 'a' codificada (f) decodifica para 'a'
    assert decode_shift('f') == 'a'


def test_c8_r1():
    # [R1/fronteira] letra 'z' codificada (e) decodifica para 'z' (limite de wrap-around)
    assert decode_shift('e') == 'z'


def test_c9_r1():
    # [R1/fronteira] letra 'e' codificada (j) decodifica para 'e'
    assert decode_shift('j') == 'e'


def test_c10_r1():
    # [R1/fronteira] letra 'v' codificada (a) decodifica para 'v' (ponto de virada do wrap-around)
    assert decode_shift('a') == 'v'


def test_c11_r1():
    # [R1/fronteira] letra 'w' codificada (b) decodifica para 'w'
    assert decode_shift('b') == 'w'


def test_c12_r1():
    # [R1/fronteira] letra 'u' codificada (z) decodifica para 'u', limite inferior do wrap
    assert decode_shift('z') == 'u'


def test_c13_r1():
    # [R1/fronteira] letra 'b' codificada (g) decodifica para 'b'
    assert decode_shift('g') == 'b'


def test_c14_r1():
    # [R1/normal] string vazia decodifica para string vazia
    assert decode_shift('') == ''


def test_c15_r1():
    # [R1/normal] decodificação preserva a ordem e repetição dos caracteres
    assert decode_shift('ffff') == 'aaaa'


def test_c16_r1():
    # [R1/normal] decodifica 'aaaaa' codificado (fffff)
    assert decode_shift('fffff') == 'aaaaa'


def test_c17_r1():
    # [R1/normal] round-trip: decodificar a saída de encode_shift('quick') retorna 'quick' (valor codificado: 'vznhp')
    assert decode_shift('vznhp') == 'quick'


def test_c18_r1():
    # [R1/normal] decodifica palavra com letras de meio do alfabeto
    assert decode_shift('ymnx') == 'tical'


def test_c19_r1():
    # [R1/normal] decodifica 'teste' codificado
    assert decode_shift('yjxyjw') == 'teste'


def test_c20_r1():
    # [R1/normal] decodifica palavra longa codificada
    assert decode_shift('ymnxfbnfrnsnsjw') == 'testingtesting'
