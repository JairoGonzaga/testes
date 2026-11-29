"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef082_prime_length."""

import math

import pytest

from alvo import prime_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'Hello' tem comprimento 5 (primo)
    r = prime_length('Hello')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'abcdcba' tem comprimento 7 (primo)
    r = prime_length('abcdcba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'kittens' tem comprimento 7 (primo)
    r = prime_length('kittens')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'orange' tem comprimento 6 (composto)
    r = prime_length('orange')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] String vazia: comprimento 0, que não é primo
    r = prime_length('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] Comprimento 1: 1 não é primo
    r = prime_length('a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Comprimento 2: menor primo
    r = prime_length('ab')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Comprimento 3: primo ímpar pequeno
    r = prime_length('abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] Comprimento 4: primeiro composto após 3
    r = prime_length('abcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Comprimento 5: primo
    r = prime_length('abcde')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Comprimento 6: composto (múltiplo de 2 e 3)
    r = prime_length('abcdef')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Comprimento 8: composto (potência de 2)
    r = prime_length('abcdefgh')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Comprimento 9: composto (3 x 3)
    r = prime_length('abcdefghi')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Comprimento 11: primo
    r = prime_length('abcdefghijk')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Comprimento 12: composto
    r = prime_length('abcdefghijkl')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Comprimento 13: primo
    r = prime_length('abcdefghijklm')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] Comprimento 15: composto (3 x 5)
    r = prime_length('abcdefghijklmno')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] String com espaços e caracteres especiais, comprimento 4 (composto)
    r = prime_length('a b!')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] String com espaços e caracteres especiais, comprimento 5 (primo)
    r = prime_length('a b c')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] String com caracteres Unicode, comprimento 3 (primo)
    r = prime_length('çãé')
    assert type(r).__name__ == 'bool'
    assert r == True
