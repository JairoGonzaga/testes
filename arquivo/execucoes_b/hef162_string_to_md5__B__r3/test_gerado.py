"""Testes gerados pela condição B (agente) para hef162_string_to_md5."""

import math

import pytest

from alvo import string_to_md5


def test_c1_r1():
    # [R1/normal] Hash MD5 de 'Hello world' conforme o exemplo da docstring
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c2_r1():
    # [R1/fronteira] String vazia deve retornar None
    assert string_to_md5('') == None


def test_c3_r1():
    # [R1/fronteira] String com um único caractere produz hash MD5 de 32 caracteres hexadecimais correspondente a 'a'
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_c4_r1():
    # [R1/normal] String contendo apenas espaço não é vazia e deve gerar hash MD5 de ' '
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c5_r1():
    # [R1/normal] Hash MD5 de 'abc' conhecido, verificando saída em hexadecimal minúsculo
    assert string_to_md5('abc') == '900150983cd24fb0d6963f7d28e17f72'
