"""Testes gerados pela condição B (agente) para hef048_is_palindrome."""

import math

import pytest

from alvo import is_palindrome


def test_c1_r1():
    # [R1/normal] String vazia é considerada palíndromo (exemplo da docstring)
    assert is_palindrome('') == True


def test_c2_r1():
    # [R1/normal] String de três caracteres que é palíndromo ('aba')
    assert is_palindrome('aba') == True


def test_c3_r1():
    # [R1/normal] String com todos os caracteres iguais é palíndromo ('aaaaa')
    assert is_palindrome('aaaaa') == True


def test_c4_r1():
    # [R1/normal] String que não é palíndromo ('zbcd')
    assert is_palindrome('zbcd') == False


def test_c5_r1():
    # [R1/fronteira] String de um único caractere é palíndromo
    assert is_palindrome('a') == True


def test_c6_r1():
    # [R1/fronteira] String de dois caracteres diferentes não é palíndromo
    assert is_palindrome('ab') == False


def test_c7_r1():
    # [R1/fronteira] String de dois caracteres iguais é palíndromo
    assert is_palindrome('aa') == True


def test_c8_r1():
    # [R1/normal] Palíndromo de comprimento par com mais de dois caracteres ('abba')
    assert is_palindrome('abba') == True


def test_c9_r1():
    # [R1/normal] String que é quase palíndromo mas falha no último caractere ('abca')
    assert is_palindrome('abca') == False


def test_c10_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas faz a string não ser palíndromo ('Aba')
    assert is_palindrome('Aba') == False
