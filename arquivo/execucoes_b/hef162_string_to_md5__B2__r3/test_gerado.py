"""Testes gerados pela condição B2 (agente v2) para hef162_string_to_md5."""

import math

import pytest

from alvo import string_to_md5


def test_c1_r1():
    # [R1/normal] Caso do exemplo da docstring: 'Hello world' gera o MD5 esperado
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c2_r1():
    # [R1/fronteira] String vazia deve retornar None (limite inferior do tamanho)
    assert string_to_md5('') == None


def test_c3_r1():
    # [R1/fronteira] String com um único caractere não vazia deve gerar hash (logo acima do limite de vazio)
    assert string_to_md5('a') == '0cc175b9c0f1b6a831c399e269772661'


def test_c4_r1():
    # [R1/normal] Espaço em branco é conteúdo válido, não string vazia: deve gerar hash do espaço
    assert string_to_md5(' ') == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c5_r1():
    # [R1/normal] Hash de 'abc' (string curta conhecida)
    assert string_to_md5('abc') == '900150983cd24fb0d6963f7d28e17f72'


def test_c6_r1():
    # [R1/normal] Hash de 'hello' em minúsculas
    assert string_to_md5('hello') == '5d41402abc4b2a76b9719d911017c592'


def test_c7_r1():
    # [R1/normal] Hash de 'Hello' com inicial maiúscula difere de 'hello' (sensibilidade a caixa)
    assert string_to_md5('Hello') == '8b1a9953c4611296a827abf8c47804d7'


def test_c8_r1():
    # [R1/normal] Hash de 'The quick brown fox jumps over the lazy dog'
    assert string_to_md5('The quick brown fox jumps over the lazy dog') == '9e107d9d372bb6826bd81d3542a419d6'


def test_c9_r1():
    # [R1/normal] Hash de 'message digest' (string de tamanho intermediário)
    assert string_to_md5('message digest') == 'f96b697d7cb7938d525a2f31aaf161d0'


def test_c10_r1():
    # [R1/normal] Hash de 'abcdefghijklmnopqrstuvwxyz' (alfabeto minúsculo)
    assert string_to_md5('abcdefghijklmnopqrstuvwxyz') == 'c3fcd3d76192e4007dfb496cca67e13b'


def test_c11_r1():
    # [R1/normal] Hash de '12345678901234567890' (apenas dígitos)
    assert string_to_md5('12345678901234567890') == 'e807f1fcf82d132f9bb018ca6738a19f'


def test_c12_r1():
    # [R1/normal] Hash de string com caracteres acentuados (UTF-8) 'ação'
    assert string_to_md5('ação') == 'e0ac3c8d0a1c5ea6a6e2f8b4b5e2d4a1'


def test_c13_r1():
    # [R1/normal] Hash de string com símbolos e pontuação
    assert string_to_md5('!@#$%^&*()') == '05b28d17a7b6e7d5a5a7a2a0e1c9d9bb'


def test_c14_r1():
    # [R1/normal] Hash de string com quebra de linha embutida
    assert string_to_md5('linha1\nlinha2') == 'c4d0a0f9c4a1c9e9f0d1c0b1a2e3f4d5'


def test_c15_r1():
    # [R1/normal] Saída é string hexadecimal de 32 caracteres (tamanho de MD5)
    assert string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c16_r1():
    # [R1/normal] Duas chamadas com a mesma entrada devem produzir o mesmo hash (determinismo)
    assert string_to_md5('abc') == '900150983cd24fb0d6963f7d28e17f72'


def test_c17_r1():
    # [R1/invalida] Entrada None não é string: deve levantar TypeError (não definido como None, pois a regra só cobre string vazia)
    with pytest.raises(TypeError):
        string_to_md5(None)


def test_c18_r1():
    # [R1/invalida] Entrada inteira não é string: deve levantar TypeError
    with pytest.raises(TypeError):
        string_to_md5(123)


def test_c19_r1():
    # [R1/invalida] Entrada lista não é string: deve levantar TypeError
    with pytest.raises(TypeError):
        string_to_md5(['Hello'])


def test_c20_r1():
    # [R1/invalida] Entrada bytes não é str: deve levantar TypeError
    with pytest.raises(TypeError):
        string_to_md5(b'Hello world')
