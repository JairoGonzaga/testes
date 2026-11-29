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
    # [R1/normal] Letra 'z' deve ser rotacionada com volta ao início do alfabeto
    r = encrypt('z')
    assert type(r).__name__ == 'str'
    assert r == 'd'


def test_c7_r1():
    # [R1/normal] Letra 'y' deve dar a volta no alfabeto
    r = encrypt('y')
    assert type(r).__name__ == 'str'
    assert r == 'c'


def test_c8_r1():
    # [R1/normal] Palavra curta com letras que dão a volta
    r = encrypt('xyz')
    assert type(r).__name__ == 'str'
    assert r == 'bcd'


def test_c9_r1():
    # [R1/normal] Palavra com todas as letras do início do alfabeto
    r = encrypt('abc')
    assert type(r).__name__ == 'str'
    assert r == 'efg'


def test_c10_r1():
    # [R1/normal] Palavra com repetição de letras
    r = encrypt('aaa')
    assert type(r).__name__ == 'str'
    assert r == 'eee'


def test_c11_r1():
    # [R1/normal] String vazia deve retornar string vazia
    r = encrypt('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c12_r1():
    # [R1/fronteira] Letra 'w' no limite antes do wrap-around (w+4 = a)
    r = encrypt('w')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c13_r1():
    # [R1/fronteira] Letra 'x' logo após o limite de wrap-around
    r = encrypt('x')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c14_r1():
    # [R1/fronteira] Letra 'v' logo antes do limite de wrap-around
    r = encrypt('v')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c15_r1():
    # [R1/normal] Palavra com todas as letras de 'a' a 'e'
    r = encrypt('abcde')
    assert type(r).__name__ == 'str'
    assert r == 'efghi'


def test_c16_r1():
    # [R1/normal] Palavra longa com letras variadas
    r = encrypt('hello')
    assert type(r).__name__ == 'str'
    assert r == 'lipps'


def test_c17_r1():
    # [R1/normal] Palavra com letras que cruzam o wrap-around
    r = encrypt('wxyz')
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c18_r1():
    # [R1/invalida] Letra maiúscula: regras não definem o comportamento, mas ela é entrada de string válida
    r = encrypt('A')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c19_r1():
    # [R1/invalida] Caractere de espaço em string: fora do alfabeto de letras
    r = encrypt('a b')
    assert type(r).__name__ == 'str'
    assert r == 'e f'
