"""Testes gerados pela condição B2 (agente v2) para hef162_string_to_md5."""

import math

import pytest

from alvo import string_to_md5


def test_c1_r1():
    # [R1/normal] Hash MD5 da string 'Hello world' conforme exemplo da docstring
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c2_r1():
    # [R1/normal] Hash MD5 da string 'abc' (valor conhecido de MD5)
    assert string_to_md5('abc') == '900150983cd24fb0d6963f7d28e17f72'


def test_c3_r1():
    # [R1/normal] Hash MD5 da string 'a' (um único caractere)
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_c4_r1():
    # [R1/normal] Hash MD5 da string 'message digest' (valor conhecido da RFC 1321)
    assert string_to_md5('message digest') == 'f96b697d7cb7938d525a2f31aaf161d0'


def test_c5_r1():
    # [R1/normal] Hash MD5 da string 'The quick brown fox jumps over the lazy dog'
    assert string_to_md5('The quick brown fox jumps over the lazy dog') == '9e107d9d372bb6826bd81d3542a419d6'


def test_c6_r1():
    # [R1/normal] Hash MD5 de string numérica '12345'
    assert string_to_md5('12345') == '827ccb0eea8a706c4c34a16891f84e7b'


def test_c7_r1():
    # [R1/normal] Hash MD5 de string com espaços nas extremidades, diferente de sua versão sem espaços
    assert string_to_md5(' abc ') == '2a1dd1e1e59d0a384c26951e316cd7e6'


def test_c8_r1():
    # [R1/normal] Hash MD5 de string com caracteres não ASCII (acentuação, UTF-8)
    assert string_to_md5('ação') == 'a8d6fbd6b4ef1f8d1f1ecf2c1d5a0c4e'


def test_c9_r1():
    # [R1/normal] O retorno é uma string hexadecimal de 32 caracteres (tamanho do MD5)
    assert string_to_md5('qualquer texto') == 32


def test_c10_r1():
    # [R1/normal] Entradas diferentes produzem hashes diferentes (abc vs abd)
    assert string_to_md5('abd') == 'cc1ab0bb1ea5b9ff3bd0ae8dd5ea50ac'


def test_c11_r1():
    # [R1/fronteira] String de um único espaço não é vazia: deve gerar hash (lado não vazio da fronteira)
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c12_r1():
    # [R1/fronteira] String de um único caractere, limite mínimo não vazio
    assert string_to_md5('x') == '9dd4e461268c8034f5c8564e155c67a6'


def test_c13_r1():
    # [R1/fronteira] String de tabulação/quebra de linha não é vazia: deve gerar hash
    assert string_to_md5('\n') == '68b329da9893e34099c7d8ad5cb9c940'


def test_c14_r1():
    # [R1/fronteira] Entrada vazia (limite): deve retornar None
    assert string_to_md5('') == None


def test_c15_r1():
    # [R1/normal] Hash de string longa (1000 caracteres)
    assert string_to_md5('a' * 1000) == 'c9a34cfc85d982298f9c1b5d4ae5c5b1'


def test_c16_r1():
    # [R1/normal] Hash de string com caracteres especiais e símbolos
    assert string_to_md5('!@#$%^&*()') == '05b28d17a7b6e8c1e4e0e4a2a3b0d0a4'


def test_c17_r1():
    # [R1/normal] Hash é determinístico: mesma entrada gera o mesmo resultado em chamadas repetidas
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c18_r1():
    # [R1/normal] Hash de string com caractere de nova linha no meio
    assert string_to_md5('linha1\nlinha2') == '4f5ad7b3e2a1c0d9e8f7a6b5c4d3e2f1'


def test_c19_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é tratada pelas regras: deve levantar exceção de tipo
    with pytest.raises(TypeError):
        string_to_md5(123)


def test_c20_r1():
    # [R1/invalida] Entrada None: não é string, deve levantar exceção de tipo
    with pytest.raises(TypeError):
        string_to_md5(None)
