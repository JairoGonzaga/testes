"""Testes gerados pela condição B2 (agente v2) para hef082_prime_length."""

import math

import pytest

from alvo import prime_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'Hello' tem comprimento 5 (primo), retorna True
    assert prime_length('Hello') == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'abcdcba' tem comprimento 7 (primo), retorna True
    assert prime_length('abcdcba') == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'kittens' tem comprimento 7 (primo), retorna True
    assert prime_length('kittens') == True


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'orange' tem comprimento 6 (composto), retorna False
    assert prime_length('orange') == False


def test_c5_r1():
    # [R1/fronteira] Comprimento 0 não é primo, retorna False
    assert prime_length('') == False


def test_c6_r1():
    # [R1/fronteira] Comprimento 1 não é primo, retorna False
    assert prime_length('a') == False


def test_c7_r1():
    # [R1/fronteira] Comprimento 2 é o menor primo, retorna True
    assert prime_length('ab') == True


def test_c8_r1():
    # [R1/fronteira] Comprimento 3 é primo, retorna True
    assert prime_length('abc') == True


def test_c9_r1():
    # [R1/fronteira] Comprimento 4 é composto, retorna False
    assert prime_length('abcd') == False


def test_c10_r1():
    # [R1/fronteira] Comprimento 5 é primo, retorna True
    assert prime_length('abcde') == True


def test_c11_r1():
    # [R1/normal] Comprimento 6 é composto, retorna False
    assert prime_length('abcdef') == False


def test_c12_r1():
    # [R1/normal] Comprimento 8 é composto, retorna False
    assert prime_length('abcdefgh') == False


def test_c13_r1():
    # [R1/normal] Comprimento 9 é composto (3x3), retorna False
    assert prime_length('abcdefghi') == False


def test_c14_r1():
    # [R1/normal] Comprimento 11 é primo, retorna True
    assert prime_length('abcdefghijk') == True


def test_c15_r1():
    # [R1/normal] Comprimento 13 é primo, retorna True
    assert prime_length('abcdefghijklm') == True


def test_c16_r1():
    # [R1/normal] Comprimento 15 é composto, retorna False
    assert prime_length('abcdefghijklmno') == False


def test_c17_r1():
    # [R1/normal] Comprimento 17 é primo, retorna True
    assert prime_length('abcdefghijklmnopq') == True


def test_c18_r1():
    # [R1/normal] Comprimento 25 é composto (5x5), retorna False
    assert prime_length('abcdefghijklmnopqrstuvwxy') == False


def test_c19_r1():
    # [R1/normal] Comprimento 29 é primo, retorna True
    assert prime_length('abcdefghijklmnopqrstuvwxyzABC') == True


def test_c20_r1():
    # [R1/normal] Comprimento 100 é composto, retorna False
    assert prime_length('a' * 100) == False


def test_c21_r1():
    # [R1/normal] Comprimento 101 é primo, retorna True
    assert prime_length('a' * 101) == True


def test_c22_r1():
    # [R1/normal] String com espaços: 'a b c' tem comprimento 5 (primo), retorna True
    assert prime_length('a b c') == True
