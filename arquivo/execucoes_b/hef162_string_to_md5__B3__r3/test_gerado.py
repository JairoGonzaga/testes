"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef162_string_to_md5."""

import math

import pytest

from alvo import string_to_md5


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'Hello world' gera o hash MD5 conhecido
    r = string_to_md5('Hello world')
    assert type(r).__name__ == 'str'
    assert r == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c2_r1():
    # [R1/normal] String de um único caractere
    r = string_to_md5('a')
    assert type(r).__name__ == 'str'
    assert r == '0cc175b9c0f1b6a831c399e269772661'


def test_c3_r1():
    # [R1/normal] String com apenas espaço (não é vazia)
    r = string_to_md5(' ')
    assert type(r).__name__ == 'str'
    assert r == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c4_r1():
    # [R1/normal] Palavra curta comum
    r = string_to_md5('abc')
    assert type(r).__name__ == 'str'
    assert r == '900150983cd24fb0d6963f7d28e17f72'


def test_c5_r1():
    # [R1/normal] Números em formato de string
    r = string_to_md5('12345')
    assert type(r).__name__ == 'str'
    assert r == '827ccb0eea8a706c4c34a16891f84e7b'


def test_c6_r1():
    # [R1/normal] String com caracteres especiais
    r = string_to_md5('a!b@c#')
    assert type(r).__name__ == 'str'
    assert r == '6ebd61d52ee810f87ac866c6bfa933d3'


def test_c7_r1():
    # [R1/normal] String com acentuação (UTF-8)
    r = string_to_md5('ação')
    assert type(r).__name__ == 'str'
    assert r == 'ce762a2c8073e0b6ad5d9bc99283af67'


def test_c9_r1():
    # [R1/normal] Diferença de caixa altera o hash
    r = string_to_md5('hello world')
    assert type(r).__name__ == 'str'
    assert r == '5eb63bbbe01eeed093cb22bb8f5acdc3'


def test_c10_r1():
    # [R1/normal] Espaço no final altera o hash
    r = string_to_md5('Hello world ')
    assert type(r).__name__ == 'str'
    assert r == 'fdcefb049629490d96f0fb14c0a2b2a9'


def test_c11_r1():
    # [R1/normal] Texto com quebra de linha
    r = string_to_md5('linha1\nlinha2')
    assert type(r).__name__ == 'str'
    assert r == '7e32570356d3889f5fb41d64399faa04'


def test_c12_r1():
    # [R1/normal] String com tabulação
    r = string_to_md5('a\tb')
    assert type(r).__name__ == 'str'
    assert r == '6f7f0b434651658d5d07ec3764180020'


def test_c13_r1():
    # [R1/normal] Frase um pouco mais longa
    r = string_to_md5('The quick brown fox')
    assert type(r).__name__ == 'str'
    assert r == 'a2004f37730b9445670a738fa0fc9ee5'


def test_c14_r1():
    # [R1/normal] Entrada passada como keyword argument 'text'
    r = string_to_md5(text='Hello world')
    assert type(r).__name__ == 'str'
    assert r == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c15_r1():
    # [R1/fronteira] Fronteira entre vazio e não vazio: string de um caractere já gera hash
    r = string_to_md5('0')
    assert type(r).__name__ == 'str'
    assert r == 'cfcd208495d565ef66e7dff9f98764da'


def test_c16_r1():
    # [R1/fronteira] String vazia (limite da regra): deve retornar None
    r = string_to_md5('')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c17_r1():
    # [R1/fronteira] Dois espaços (próximo do vazio, não vazio)
    r = string_to_md5('  ')
    assert type(r).__name__ == 'str'
    assert r == '23b58def11b45727d3351702515f86af'


def test_c18_r1():
    # [R1/fronteira] String com apenas uma quebra de linha (não vazia)
    r = string_to_md5('\n')
    assert type(r).__name__ == 'str'
    assert r == '68b329da9893e34099c7d8ad5cb9c940'
