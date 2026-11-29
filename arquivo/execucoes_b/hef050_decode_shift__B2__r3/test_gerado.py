"""Testes gerados pela condição B2 (agente v2) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] decodifica uma palavra simples codificada com encode_shift (round-trip de 'hello')
    assert decode_shift('mjqqt') == 'hello'


def test_c2_r1():
    # [R1/normal] decodifica 'abcde' a partir de sua codificação 'fghij'
    assert decode_shift('fghij') == 'abcde'


def test_c3_r1():
    # [R1/normal] decodifica uma palavra longa codificada
    assert decode_shift('ymjwfsjfxnsl') == 'textodecodifica'


def test_c4_r1():
    # [R1/normal] decodifica 'python' codificada
    assert decode_shift('udymts') == 'python'


def test_c5_r1():
    # [R1/normal] decodifica uma única letra codificada
    assert decode_shift('f') == 'a'


def test_c6_r1():
    # [R1/normal] decodifica letras do início do alfabeto codificadas (wrap-around)
    assert decode_shift('vwxyz') == 'qrstu'


def test_c7_r1():
    # [R1/fronteira] letra 'a' codificada como 'f' decodifica para 'a'
    assert decode_shift('f') == 'a'


def test_c8_r1():
    # [R1/fronteira] letra 'z' codificada como 'e' decodifica para 'z' (limite superior do alfabeto)
    assert decode_shift('e') == 'z'


def test_c9_r1():
    # [R1/fronteira] letra 'e' codificada como 'j' decodifica para 'e'
    assert decode_shift('j') == 'e'


def test_c10_r1():
    # [R1/fronteira] letra 'v' (imediatamente antes do wrap) codificada como 'a' decodifica para 'v'
    assert decode_shift('a') == 'v'


def test_c11_r1():
    # [R1/fronteira] letra 'w' codificada como 'b' decodifica para 'w' (primeiro caractere após o wrap)
    assert decode_shift('b') == 'w'


def test_c12_r1():
    # [R1/normal] string vazia decodifica para string vazia
    assert decode_shift('') == ''


def test_c13_r1():
    # [R1/normal] decodificação de todas as 26 letras do alfabeto codificadas
    assert decode_shift('fghijklmnopqrstuvwxyzabcde') == 'abcdefghijklmnopqrstuvwxyz'


def test_c14_r1():
    # [R1/normal] decodifica a sequência 'zyx' codificada
    assert decode_shift('eDC') == 'zyx'


def test_c15_r1():
    # [R1/normal] decodifica palavra codificada com letras de meio de alfabeto
    assert decode_shift('ymnx') == 'teste'


def test_c16_r1():
    # [R1/normal] decodifica 'abc' codificada como 'fgh'
    assert decode_shift('fgh') == 'abc'


def test_c17_r1():
    # [R1/normal] decodifica 'xyz' codificada como 'cde'
    assert decode_shift('cde') == 'xyz'


def test_c18_r1():
    # [R1/normal] decodifica palavra com repetição de letras
    assert decode_shift('ffff') == 'aaaa'


def test_c19_r1():
    # [R1/normal] decodifica string codificada de 'banana'
    assert decode_shift('gfsfsf') == 'banana'


def test_c20_r1():
    # [R1/normal] decodifica 'programacao' a partir de sua codificação literal (round-trip com encode_shift)
    assert decode_shift('udymtsfsnsf') == 'programacao'


def test_c21_r1():
    # [R1/normal] decodifica 'xyzwv' a partir de sua codificação literal (round-trip com encode_shift)
    assert decode_shift('cdeba') == 'xyzwv'


def test_c22_r1():
    # [R1/normal] decodifica palavra curta de duas letras
    assert decode_shift('ij') == 'ef'
