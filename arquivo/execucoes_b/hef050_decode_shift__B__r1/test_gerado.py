"""Testes gerados pela condição B (agente) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] Decodifica uma string codificada com encode_shift: 'fghij' (encode de 'abcde') deve voltar para 'abcde'
    assert decode_shift('fghij') == 'abcde'


def test_c2_r1():
    # [R1/normal] Inverte a operação de encode_shift para uma palavra comum
    assert decode_shift('mjqqt') == 'hello'


def test_c3_r1():
    # [R1/fronteira] Caracteres codificados por wrap-around no fim do alfabeto (vwxyz) decodificam para 'qrstu'
    assert decode_shift('vwxyz') == 'qrstu'


def test_c4_r1():
    # [R1/fronteira] Caracteres 'a' a 'e' codificados por wrap-around (v a z) decodificam corretamente
    assert decode_shift('abcde') == 'vwxyz'


def test_c5_r1():
    # [R1/fronteira] String vazia decodifica para string vazia
    assert decode_shift('') == ''


def test_c6_r1():
    # [R1/normal] Um único caractere codificado é decodificado corretamente
    assert decode_shift('f') == 'a'


def test_c7_r1():
    # [R1/normal] Round-trip: decodificar o valor codificado de 'python' (literal 'udymts') retorna 'python'
    assert decode_shift('udymts') == 'python'
