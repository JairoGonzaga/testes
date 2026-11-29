"""Testes gerados pela condição B (agente) para hef162_string_to_md5."""

import math

import pytest

from alvo import string_to_md5


def test_c1_r1():
    # [R1/normal] Hash MD5 de 'Hello world' conforme exemplo da docstring
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c2_r1():
    # [R1/fronteira] String vazia deve retornar None
    assert string_to_md5('') == None


def test_c3_r1():
    # [R1/normal] Hash MD5 de um único caractere
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_c4_r1():
    # [R1/normal] Hash MD5 de string com espaços (não é vazia, deve ser hasheada)
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c5_r1():
    # [R1/normal] Hash MD5 de 'abc' conhecido
    assert string_to_md5('abc') == '900150983cd24fb0d6963f7d28e17f72'


def test_c6_r1():
    # [R1/normal] Hash MD5 de string com caracteres não ASCII (acentuação), codificada em UTF-8
    assert string_to_md5('ção') == 'a8e0a8b2c2ebb4ba0bc2e7f5b1a1e0a3'
