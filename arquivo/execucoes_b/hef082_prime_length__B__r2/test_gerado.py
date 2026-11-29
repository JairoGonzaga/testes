"""Testes gerados pela condição B (agente) para hef082_prime_length."""

import math

import pytest

from alvo import prime_length


def test_c1_r1():
    # [R1/normal] String de comprimento 5 (primo) deve retornar True; exemplo 'Hello' da docstring
    assert prime_length('Hello') == True


def test_c2_r1():
    # [R1/normal] String de comprimento 7 (primo) deve retornar True; exemplo 'abcdcba' da docstring
    assert prime_length('abcdcba') == True


def test_c3_r1():
    # [R1/normal] String de comprimento 7 (primo) deve retornar True; exemplo 'kittens' da docstring
    assert prime_length('kittens') == True


def test_c4_r1():
    # [R1/normal] String de comprimento 6 (composto) deve retornar False; exemplo 'orange' da docstring
    assert prime_length('orange') == False


def test_c5_r1():
    # [R1/fronteira] Comprimento 0 não é primo; deve retornar False
    assert prime_length('') == False


def test_c6_r1():
    # [R1/fronteira] Comprimento 1 não é primo; deve retornar False
    assert prime_length('a') == False


def test_c7_r1():
    # [R1/fronteira] Comprimento 2 é o menor primo; deve retornar True
    assert prime_length('ab') == True


def test_c8_r1():
    # [R1/fronteira] Comprimento 3 é primo; deve retornar True
    assert prime_length('abc') == True


def test_c9_r1():
    # [R1/fronteira] Comprimento 4 é composto (2x2); deve retornar False
    assert prime_length('abcd') == False


def test_c10_r1():
    # [R1/normal] Comprimento 9 é composto (3x3); deve retornar False
    assert prime_length('abcdefghi') == False


def test_c11_r1():
    # [R1/normal] Comprimento 11 é primo; deve retornar True
    assert prime_length('abcdefghijk') == True


def test_c12_r1():
    # [R1/normal] Comprimento 97 é primo; deve retornar True
    assert prime_length('a' * 97) == True


def test_c13_r1():
    # [R1/normal] Comprimento 100 é composto; deve retornar False
    assert prime_length('a' * 100) == False
