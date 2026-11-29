"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef082_prime_length."""

import math

import pytest

from alvo import prime_length


def test_c1_r1():
    # [R1/normal] string de comprimento 5 (primo) deve retornar True
    r = prime_length('abcde')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] string 'Hello' (comprimento 5, primo) retorna True, exemplo da docstring
    r = prime_length('Hello')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] string 'abcdcba' (comprimento 7, primo) retorna True, exemplo da docstring
    r = prime_length('abcdcba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] string 'kittens' (comprimento 7, primo) retorna True, exemplo da docstring
    r = prime_length('kittens')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] string 'orange' (comprimento 6, composto) retorna False, exemplo da docstring
    r = prime_length('orange')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] string de comprimento 4 (composto par) retorna False
    r = prime_length('abcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] string de comprimento 9 (composto ímpar, 3x3) retorna False
    r = prime_length('abcdefghi')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] string de comprimento 11 (primo) retorna True
    r = prime_length('abcdefghijk')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] string de comprimento 13 (primo) retorna True
    r = prime_length('abcdefghijklm')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] string de comprimento 15 (composto) retorna False
    r = prime_length('abcdefghijklmno')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] comprimento 0 (string vazia) não é primo, retorna False
    r = prime_length('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] comprimento 1 não é primo, retorna False
    r = prime_length('a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] comprimento 2 é o menor primo, retorna True
    r = prime_length('ab')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] comprimento 3 é primo, retorna True
    r = prime_length('abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] comprimento 6 é composto logo após o primo 5, retorna False
    r = prime_length('abcdef')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] comprimento 7 é primo logo após o composto 6, retorna True
    r = prime_length('abcdefg')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] string com espaços e caracteres especiais de comprimento 5 (primo) retorna True
    r = prime_length('a b!c')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] string de comprimento 10 (composto) com caracteres unicode retorna False
    r = prime_length('áéíóúáéíóú')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] string de comprimento 17 (primo) retorna True
    r = prime_length('abcdefghijklmnopq')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] string de comprimento 25 (composto 5x5) retorna False
    r = prime_length('abcdefghijklmnopqrstuvwxy')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] string de comprimento 19 (primo) retorna True
    r = prime_length('abcdefghijklmnopqrs')
    assert type(r).__name__ == 'bool'
    assert r == True
