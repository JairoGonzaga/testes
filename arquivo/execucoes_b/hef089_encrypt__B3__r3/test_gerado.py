"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef089_encrypt."""

import math

import pytest

from alvo import encrypt


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'hi' deve virar 'lm'
    r = encrypt('hi')
    assert type(r).__name__ == 'str'
    assert r == 'lm'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'asdfghjkl' deve virar 'ewhjklnop'
    r = encrypt('asdfghjkl')
    assert type(r).__name__ == 'str'
    assert r == 'ewhjklnop'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'gf' deve virar 'kj'
    r = encrypt('gf')
    assert type(r).__name__ == 'str'
    assert r == 'kj'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'et' deve virar 'ix'
    r = encrypt('et')
    assert type(r).__name__ == 'str'
    assert r == 'ix'


def test_c5_r1():
    # [R1/normal] Uma única letra minúscula no meio do alfabeto
    r = encrypt('a')
    assert type(r).__name__ == 'str'
    assert r == 'e'


def test_c6_r1():
    # [R1/normal] Letra 'z' deve dar volta ao início do alfabeto (rotação circular)
    r = encrypt('z')
    assert type(r).__name__ == 'str'
    assert r == 'd'


def test_c7_r1():
    # [R1/normal] Letra 'y' deve dar a volta (wrap-around) para 'c'
    r = encrypt('y')
    assert type(r).__name__ == 'str'
    assert r == 'c'


def test_c8_r1():
    # [R1/fronteira] Letra 'w' (última a não dar volta, deslocamento de 4 posições) para 'a'
    r = encrypt('w')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c9_r1():
    # [R1/fronteira] Letra 'x' (primeira a dar volta com deslocamento de 4)
    r = encrypt('x')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c10_r1():
    # [R1/normal] String com todas as letras do alfabeto minúsculo
    r = encrypt('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'str'
    assert r == 'efghijklmnopqrstuvwxyzabcd'


def test_c11_r1():
    # [R1/normal] Palavra com repetição de letras
    r = encrypt('aaa')
    assert type(r).__name__ == 'str'
    assert r == 'eee'


def test_c12_r1():
    # [R1/normal] Palavra curta comum em inglês
    r = encrypt('hello')
    assert type(r).__name__ == 'str'
    assert r == 'lipps'


def test_c13_r1():
    # [R1/fronteira] String vazia: deve retornar string vazia
    r = encrypt('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/normal] Duas letras consecutivas com wrap-around ('yz')
    r = encrypt('yz')
    assert type(r).__name__ == 'str'
    assert r == 'cd'


def test_c15_r1():
    # [R1/normal] Palavra 'zebra' com wrap-around no início
    r = encrypt('zebra')
    assert type(r).__name__ == 'str'
    assert r == 'difve'


def test_c16_r1():
    # [R1/normal] Letra 'm' (início da faixa que não dá volta no alfabeto)
    r = encrypt('m')
    assert type(r).__name__ == 'str'
    assert r == 'q'


def test_c17_r1():
    # [R1/normal] Palavra 'test' com letras variadas
    r = encrypt('test')
    assert type(r).__name__ == 'str'
    assert r == 'xiwx'


def test_c18_r1():
    # [R1/normal] Palavra 'python' com letras variadas
    r = encrypt('python')
    assert type(r).__name__ == 'str'
    assert r == 'tcxlsr'


def test_c19_r1():
    # [R1/normal] Palavra 'abc' (sequência inicial do alfabeto)
    r = encrypt('abc')
    assert type(r).__name__ == 'str'
    assert r == 'efg'


def test_c20_r1():
    # [R1/normal] Palavra 'xyz' (sequência final que dá volta)
    r = encrypt('xyz')
    assert type(r).__name__ == 'str'
    assert r == 'bcd'


def test_c21_r1():
    # [R1/normal] Palavra 'mnop' (letras no meio do alfabeto)
    r = encrypt('mnop')
    assert type(r).__name__ == 'str'
    assert r == 'qrst'


def test_c22_r1():
    # [R1/normal] Palavra 'code' com letras mistas
    r = encrypt('code')
    assert type(r).__name__ == 'str'
    assert r == 'gshi'
