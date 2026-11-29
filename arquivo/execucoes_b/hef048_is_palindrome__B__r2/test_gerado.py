"""Testes gerados pela condição B (agente) para hef048_is_palindrome."""

import math

import pytest

from alvo import is_palindrome


def test_c1_r1():
    # [R1/fronteira] String vazia é palíndromo (caso-limite da docstring)
    assert is_palindrome('') == True


def test_c2_r1():
    # [R1/normal] Palíndromo ímpar de três caracteres ('aba') retorna True
    assert is_palindrome('aba') == True


def test_c3_r1():
    # [R1/normal] String composta por caracteres repetidos ('aaaaa') é palíndromo
    assert is_palindrome('aaaaa') == True


def test_c4_r1():
    # [R1/normal] String que não é palíndromo ('zbcd') retorna False
    assert is_palindrome('zbcd') == False


def test_c5_r1():
    # [R1/fronteira] Caractere único é palíndromo (menor string não vazia)
    assert is_palindrome('a') == True


def test_c6_r1():
    # [R1/fronteira] Palíndromo de comprimento par ('abba') retorna True
    assert is_palindrome('abba') == True


def test_c7_r1():
    # [R1/fronteira] Dois caracteres diferentes ('ab') não formam palíndromo
    assert is_palindrome('ab') == False


def test_c8_r1():
    # [R1/normal] Palíndromo longo com estrutura espelhada retorna True
    assert is_palindrome('racecar') == True


def test_c9_r1():
    # [R1/fronteira] Palíndromo quase correto, com a última letra diferente, retorna False
    assert is_palindrome('abcb a') == False
