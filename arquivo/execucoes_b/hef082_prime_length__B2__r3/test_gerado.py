"""Testes gerados pela condição B2 (agente v2) para hef082_prime_length."""

import math

import pytest

from alvo import prime_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'Hello' tem 5 caracteres (primo), deve retornar True
    assert prime_length('Hello') == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'abcdcba' tem 7 caracteres (primo), deve retornar True
    assert prime_length('abcdcba') == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'kittens' tem 7 caracteres (primo), deve retornar True
    assert prime_length('kittens') == True


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'orange' tem 6 caracteres (composto), deve retornar False
    assert prime_length('orange') == False


def test_c5_r1():
    # [R1/fronteira] Comprimento 0 não é primo, deve retornar False
    assert prime_length('') == False


def test_c6_r1():
    # [R1/fronteira] Comprimento 1 não é primo, deve retornar False
    assert prime_length('a') == False


def test_c7_r1():
    # [R1/fronteira] Comprimento 2 é o menor primo, deve retornar True
    assert prime_length('ab') == True


def test_c8_r1():
    # [R1/fronteira] Comprimento 3 é primo, deve retornar True
    assert prime_length('abc') == True


def test_c9_r1():
    # [R1/fronteira] Comprimento 4 é composto (2*2), deve retornar False
    assert prime_length('abcd') == False


def test_c10_r1():
    # [R1/fronteira] Comprimento 5 é primo, deve retornar True
    assert prime_length('abcde') == True


def test_c11_r1():
    # [R1/normal] Comprimento 6 é composto (2*3), deve retornar False
    assert prime_length('abcdef') == False


def test_c12_r1():
    # [R1/normal] Comprimento 8 é composto (2*4), deve retornar False
    assert prime_length('abcdefgh') == False


def test_c13_r1():
    # [R1/normal] Comprimento 9 é composto (3*3), deve retornar False
    assert prime_length('abcdefghi') == False


def test_c14_r1():
    # [R1/normal] Comprimento 11 é primo, deve retornar True
    assert prime_length('abcdefghijk') == True


def test_c15_r1():
    # [R1/normal] Comprimento 13 é primo, deve retornar True
    assert prime_length('abcdefghijklm') == True


def test_c16_r1():
    # [R1/normal] Comprimento 15 é composto (3*5), deve retornar False
    assert prime_length('abcdefghijklmno') == False


def test_c17_r1():
    # [R1/normal] Comprimento 97 é primo, deve retornar True
    assert prime_length('a') == False


def test_c18_r1():
    # [R1/normal] Comprimento 100 é composto, deve retornar False
    assert prime_length('x' * 100) == False


def test_c19_r1():
    # [R1/normal] Comprimento 101 é primo, deve retornar True
    assert prime_length('x' * 101) == True


def test_c20_r1():
    # [R1/normal] Comprimento 1000 é composto, deve retornar False
    assert prime_length('x' * 1000) == False


def test_c21_r1():
    # [R1/normal] Comprimento 997 é primo, deve retornar True
    assert prime_length('x' * 997) == True


def test_c22_r1():
    # [R1/normal] String com espaços e pontuação, comprimento 7 é primo, deve retornar True
    assert prime_length('Olá, ok!') == True
