"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef082_prime_length."""

import math

import pytest

from alvo import prime_length


def test_c1_r1():
    # [R1/normal] String de exemplo 'Hello' (comprimento 5, primo) deve resultar em True
    r = prime_length('Hello')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] String 'abcdcba' (comprimento 7, primo) deve resultar em True
    r = prime_length('abcdcba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] String 'kittens' (comprimento 7, primo) deve resultar em True
    r = prime_length('kittens')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] String 'orange' (comprimento 6, composto) deve resultar em False
    r = prime_length('orange')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] String vazia (comprimento 0, não é primo) deve resultar em False
    r = prime_length('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] String de comprimento 1 (1 não é primo) deve resultar em False
    r = prime_length('a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] String de comprimento 2 (menor primo) deve resultar em True
    r = prime_length('ab')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] String de comprimento 3 (primo) deve resultar em True
    r = prime_length('abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] String de comprimento 4 (composto, logo após o primo 3) deve resultar em False
    r = prime_length('abcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] String de comprimento 5 (primo) deve resultar em True
    r = prime_length('abcde')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] String de comprimento 6 (composto) deve resultar em False
    r = prime_length('abcdef')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] String de comprimento 7 (primo) deve resultar em True
    r = prime_length('abcdefg')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] String de comprimento 8 (composto) deve resultar em False
    r = prime_length('abcdefgh')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] String de comprimento 9 (composto, 3x3) deve resultar em False
    r = prime_length('abcdefghi')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] String de comprimento 11 (primo) deve resultar em True
    r = prime_length('abcdefghijk')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] String de comprimento 10 (composto) deve resultar em False
    r = prime_length('abcdefghij')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] String de comprimento 13 (primo) deve resultar em True
    r = prime_length('abcdefghijklm')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] String de comprimento 15 (composto, 3x5) deve resultar em False
    r = prime_length('abcdefghijklmno')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] String com espaços de comprimento 2 (primo) deve resultar em True
    r = prime_length('a ')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] String com caracteres especiais de comprimento 4 (composto) deve resultar em False
    r = prime_length('a!b?')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] String com acentos de comprimento 3 (primo) deve resultar em True
    r = prime_length('áéí')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] String de comprimento 17 (primo) deve resultar em True
    r = prime_length('abcdefghijklmnopq')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/normal] String de comprimento 21 (composto, 3x7) deve resultar em False
    r = prime_length('abcdefghijklmnopqrstu')
    assert type(r).__name__ == 'bool'
    assert r == False
