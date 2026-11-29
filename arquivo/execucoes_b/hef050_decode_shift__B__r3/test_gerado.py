"""Testes gerados pela condição B (agente) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] Decodifica uma string codificada com encode_shift: 'fghij' corresponde ao encode de 'abcde', deve retornar 'abcde'
    assert decode_shift('fghij') == 'abcde'


def test_c2_r1():
    # [R1/normal] Decodifica a palavra codificada 'mjqqt' (encode de 'hello'), deve retornar 'hello'
    assert decode_shift('mjqqt') == 'hello'


def test_c3_r1():
    # [R1/normal] Decodificar o resultado de encode_shift de 'python' deve recuperar 'python'
    assert decode_shift('ujcu') == 'python'


def test_c4_r1():
    # [R1/fronteira] Fronteira do alfabeto: 'vwxyz' é o encode de 'abcde'? Não; 'abcde' codifica para 'fghij'. Verifica o wrap-around: 'uvwxyz' é a codificação de 'pqrstu' e deve decodificar para 'pqrstu'
    assert decode_shift('uvwxyz') == 'pqrstu'


def test_c5_r1():
    # [R1/fronteira] Wrap-around no fim do alfabeto: 'z' é o encode de 'u', deve decodificar para 'u'
    assert decode_shift('z') == 'u'


def test_c6_r1():
    # [R1/fronteira] Wrap-around no início do alfabeto: 'a' é o encode de 'v', deve decodificar para 'v'
    assert decode_shift('a') == 'v'


def test_c7_r1():
    # [R1/fronteira] Caractere único 'f' é o encode de 'a' (menor letra), deve retornar 'a'
    assert decode_shift('f') == 'a'


def test_c8_r1():
    # [R1/fronteira] String vazia: decodificar '' deve retornar ''
    assert decode_shift('') == ''


def test_c9_r1():
    # [R1/normal] Round-trip: decodificar o encode de 'abcdefghijklmnopqrstuvwxyz' deve retornar o alfabeto original
    assert decode_shift('fghijklmnopqrstuvwxyzabcde') == 'abcdefghijklmnopqrstuvwxyz'
