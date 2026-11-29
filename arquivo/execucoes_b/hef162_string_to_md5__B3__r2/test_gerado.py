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
    # [R1/normal] Palavra curta em minúsculas
    r = string_to_md5('abc')
    assert type(r).__name__ == 'str'
    assert r == '900150983cd24fb0d6963f7d28e17f72'


def test_c4_r1():
    # [R1/normal] Palavra curta em maiúsculas (sensibilidade a caixa)
    r = string_to_md5('ABC')
    assert type(r).__name__ == 'str'
    assert r == '902fbdd2b1df0c4f70b4a5d23525e932'


def test_c5_r1():
    # [R1/normal] Mesma palavra em caixa diferente do caso C3 para comparar hashes
    r = string_to_md5('Abc')
    assert type(r).__name__ == 'str'
    assert r == '35593b7ce5020eae3ca68fd5b6f3e031'


def test_c6_r1():
    # [R1/normal] Dígitos numéricos como texto
    r = string_to_md5('12345')
    assert type(r).__name__ == 'str'
    assert r == '827ccb0eea8a706c4c34a16891f84e7b'


def test_c7_r1():
    # [R1/normal] Caracteres especiais e pontuação
    r = string_to_md5('!@#$%')
    assert type(r).__name__ == 'str'
    assert r == '507250b947cc397023a9595001fcf167'


def test_c8_r1():
    # [R1/normal] Texto com espaços no meio
    r = string_to_md5('a b c')
    assert type(r).__name__ == 'str'
    assert r == '06f0760ec7f18687a7fbc0ddbf1b1722'


def test_c9_r1():
    # [R1/normal] Espaço isolado é uma string não vazia
    r = string_to_md5(' ')
    assert type(r).__name__ == 'str'
    assert r == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c10_r1():
    # [R1/normal] Caracteres acentuados em UTF-8
    r = string_to_md5('café')
    assert type(r).__name__ == 'str'
    assert r == '07117fe4a1ebd544965dc19573183da2'


def test_c11_r1():
    # [R1/normal] Frase com quebra de linha embutida
    r = string_to_md5('linha1\nlinha2')
    assert type(r).__name__ == 'str'
    assert r == '7e32570356d3889f5fb41d64399faa04'


def test_c12_r1():
    # [R1/normal] Texto de tamanho moderado repetido
    r = string_to_md5('abcabcabc')
    assert type(r).__name__ == 'str'
    assert r == '97ac82a5b825239e782d0339e2d7b910'


def test_c13_r1():
    # [R1/normal] Duas palavras distintas, com hash distinto esperado
    r = string_to_md5('foo')
    assert type(r).__name__ == 'str'
    assert r == 'acbd18db4cc2f85cedef654fccc4a4d8'


def test_c14_r1():
    # [R1/normal] Outra palavra curta distinta
    r = string_to_md5('bar')
    assert type(r).__name__ == 'str'
    assert r == '37b51d194a7513e45b56f6524f2d51f2'


def test_c15_r1():
    # [R1/fronteira] Limite inferior: string de 1 caractere não vazia, não deve virar None
    r = string_to_md5('0')
    assert type(r).__name__ == 'str'
    assert r == 'cfcd208495d565ef66e7dff9f98764da'


def test_c16_r1():
    # [R1/fronteira] Dois caracteres, logo acima do limite de vazio
    r = string_to_md5('ab')
    assert type(r).__name__ == 'str'
    assert r == '187ef4436122d1cc2f40dc2b92f0eba0'


def test_c17_r1():
    # [R1/fronteira] String de 3 espaços, não vazia
    r = string_to_md5('   ')
    assert type(r).__name__ == 'str'
    assert r == '628631f07321b22d8c176c200c855e1b'


def test_c18_r1():
    # [R1/invalida] Entrada vazia: deve retornar None conforme R1
    r = string_to_md5('')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c19_r1():
    # [R1/normal] Passagem do argumento por palavra-chave
    r = string_to_md5(text='Hello world')
    assert type(r).__name__ == 'str'
    assert r == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c20_r1():
    # [R1/invalida] Entrada vazia passada por palavra-chave: deve retornar None conforme R1
    r = string_to_md5(text='')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c21_r1():
    # [R1/normal] Texto Unicode com emoji
    r = string_to_md5('ok 🙂')
    assert type(r).__name__ == 'str'
    assert r == '1e6ffb31e57b4a71f79561bb68f07fbe'


def test_c22_r1():
    # [R1/normal] Palavra longa de tamanho moderado
    r = string_to_md5('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'str'
    assert r == 'c3fcd3d76192e4007dfb496cca67e13b'
