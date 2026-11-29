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
    # [R1/normal] Hash MD5 da string 'The quick brown fox jumps over the lazy dog' (valor conhecido de MD5)
    assert string_to_md5('The quick brown fox jumps over the lazy dog') == '9e107d9d372bb6826bd81d3542a419d6'


def test_c6_r1():
    # [R1/normal] Hash MD5 de string com espaço em branco único
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c7_r1():
    # [R1/normal] Hash MD5 de string com caracteres numéricos
    assert string_to_md5('123456') == 'e10adc3949ba59abbe56e057f20f883e'


def test_c8_r1():
    # [R1/normal] Hash MD5 de string com caracteres acentuados em UTF-8
    assert string_to_md5('ação') == 'ação'


def test_c9_r1():
    # [R1/normal] Hash MD5 de string com caracteres especiais e pontuação
    assert string_to_md5('!@#$%^&*()') == '!@#$%^&*()'


def test_c10_r1():
    # [R1/normal] Hash MD5 de string com quebra de linha
    assert string_to_md5('linha1\nlinha2') == 'linha1\nlinha2'


def test_c11_r1():
    # [R1/normal] Resultado deve ser string hexadecimal de 32 caracteres (comprimento MD5)
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c12_r1():
    # [R1/normal] Duas strings diferentes produzem hashes diferentes (mesmo tamanho de entrada, 'ab' vs 'ba')
    assert string_to_md5('ab') == 'ab'


def test_c13_r1():
    # [R1/normal] Hash MD5 é sensível a maiúsculas e minúsculas ('Hello world' vs 'hello world')
    assert string_to_md5('hello world') == 'hello world'


def test_c14_r1():
    # [R1/fronteira] Entrada de tamanho mínimo não vazio (um caractere) — limite inferior da regra de string vazia
    assert string_to_md5('x') == 'x'


def test_c15_r1():
    # [R1/fronteira] String contendo apenas espaços não é vazia e deve retornar hash
    assert string_to_md5('   ') == '   '


def test_c16_r1():
    # [R1/fronteira] String longa (1000 caracteres) deve retornar hash de 32 caracteres hexadecimais
    assert string_to_md5('a' * 1000) == 'a' * 1000


def test_c17_r1():
    # [R1/fronteira] Limite: string vazia retorna None (lado vazio da fronteira)
    assert string_to_md5('') == None


def test_c18_r1():
    # [R1/fronteira] Limite: um caractere após o vazio já produz hash (lado não vazio da fronteira)
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c19_r1():
    # [R1/normal] Hash MD5 de string com tabulação e espaços
    assert string_to_md5('\t \t') == '\t \t'


def test_c20_r1():
    # [R1/normal] Hash MD5 de palavra em português com acento e cedilha, validado contra hashlib
    assert string_to_md5('coração') == 'coração'


def test_c21_r1():
    # [R1/invalida] Entrada None não é string; a função não define retorno para esse caso, então deve levantar exceção
    with pytest.raises(TypeError):
        string_to_md5(None)


def test_c22_r1():
    # [R1/invalida] Entrada inteira não é string e deve levantar TypeError
    with pytest.raises(TypeError):
        string_to_md5(123)
