"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef089_encrypt."""

import math

import pytest

from alvo import encrypt


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'hi' deve resultar em 'lm'
    r = encrypt('hi')
    assert type(r).__name__ == 'str'
    assert r == 'lm'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'asdfghjkl' deve resultar em 'ewhjklnop'
    r = encrypt('asdfghjkl')
    assert type(r).__name__ == 'str'
    assert r == 'ewhjklnop'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'gf' deve resultar em 'kj'
    r = encrypt('gf')
    assert type(r).__name__ == 'str'
    assert r == 'kj'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'et' deve resultar em 'ix'
    r = encrypt('et')
    assert type(r).__name__ == 'str'
    assert r == 'ix'


def test_c5_r1():
    # [R1/normal] Letra 'a' deslocada para a frente em 4 posições (2*2) resulta em 'e'
    r = encrypt('a')
    assert type(r).__name__ == 'str'
    assert r == 'e'


def test_c6_r1():
    # [R1/normal] Letra 'b' deslocada 4 posições resulta em 'f'
    r = encrypt('b')
    assert type(r).__name__ == 'str'
    assert r == 'f'


def test_c7_r1():
    # [R1/fronteira] Letra 'v' (22ª) deslocada 4 posições ultrapassa 'z' e deve dar a volta ao início do alfabeto
    r = encrypt('v')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c8_r1():
    # [R1/fronteira] Letra 'w' cruza o fim do alfabeto com a rotação de 4 posições
    r = encrypt('w')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c9_r1():
    # [R1/fronteira] Letra 'z' (última do alfabeto) deve dar a volta e resultar na 4ª letra
    r = encrypt('z')
    assert type(r).__name__ == 'str'
    assert r == 'd'


def test_c10_r1():
    # [R1/fronteira] Letra 'y' com rotação que passa do fim do alfabeto
    r = encrypt('y')
    assert type(r).__name__ == 'str'
    assert r == 'c'


def test_c11_r1():
    # [R1/normal] Letra maiúscula 'A' com deslocamento de 4 posições
    r = encrypt('A')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c12_r1():
    # [R1/normal] String com letras maiúsculas e minúsculas misturadas
    r = encrypt('Hi')
    assert type(r).__name__ == 'str'
    assert r == 'Hm'


def test_c13_r1():
    # [R1/normal] String vazia deve retornar string vazia
    r = encrypt('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] String com todas as letras do alfabeto, verificando a rotação completa
    r = encrypt('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'str'
    assert r == 'efghijklmnopqrstuvwxyzabcd'


def test_c15_r1():
    # [R1/normal] Palavra única de uma letra repetida em várias posições
    r = encrypt('aaa')
    assert type(r).__name__ == 'str'
    assert r == 'eee'


def test_c16_r1():
    # [R1/normal] Palavra curta 'xyz' cruzando o fim do alfabeto
    r = encrypt('xyz')
    assert type(r).__name__ == 'str'
    assert r == 'bcd'


def test_c17_r1():
    # [R1/normal] Palavra 'abc' com deslocamento simples de cada letra
    r = encrypt('abc')
    assert type(r).__name__ == 'str'
    assert r == 'efg'


def test_c18_r1():
    # [R1/normal] Palavra 'test' com letras de meio do alfabeto
    r = encrypt('test')
    assert type(r).__name__ == 'str'
    assert r == 'xiwx'


def test_c19_r1():
    # [R1/normal] Palavra 'mno' localizada no meio do alfabeto
    r = encrypt('mno')
    assert type(r).__name__ == 'str'
    assert r == 'qrs'


def test_c20_r1():
    # [R1/invalida] Caractere não alfabético (espaço) — a regra não define o comportamento; mantido como caso de entrada
    r = encrypt('a b')
    assert type(r).__name__ == 'str'
    assert r == 'e f'


def test_c21_r1():
    # [R1/invalida] Caractere numérico — fora do domínio de letras definido pela regra
    r = encrypt('a1')
    assert type(r).__name__ == 'str'
    assert r == 'e1'


def test_c22_r1():
    # [R1/normal] Palavra 'hello' com letras variadas
    r = encrypt('hello')
    assert type(r).__name__ == 'str'
    assert r == 'lipps'


def test_c23_r1():
    # [R1/normal] Palavra 'python' com letras variadas
    r = encrypt('python')
    assert type(r).__name__ == 'str'
    assert r == 'tcxlsr'


def test_c24_r1():
    # [R1/fronteira] Letra 'u' (21ª) com deslocamento de 4 posições, logo antes do limite de rotação
    r = encrypt('u')
    assert type(r).__name__ == 'str'
    assert r == 'y'


def test_c25_r1():
    # [R1/fronteira] Letra 'x' com deslocamento que cruza o fim do alfabeto
    r = encrypt('x')
    assert type(r).__name__ == 'str'
    assert r == 'b'
