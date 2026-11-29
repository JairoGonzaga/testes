"""Testes gerados pela condição B (agente) para hef048_is_palindrome."""

import math

import pytest

from alvo import is_palindrome


def test_c1_r1():
    # [R1/fronteira] String vazia é considerada palíndromo
    assert is_palindrome('') == True


def test_c2_r1():
    # [R1/normal] Palíndromo ímpar de três caracteres
    assert is_palindrome('aba') == True


def test_c3_r1():
    # [R1/normal] String com todos os caracteres iguais é palíndromo
    assert is_palindrome('aaaaa') == True


def test_c4_r1():
    # [R1/normal] String que não é palíndromo retorna False
    assert is_palindrome('zbcd') == False


def test_c5_r1():
    # [R1/fronteira] Um único caractere é palíndromo
    assert is_palindrome('a') == True


def test_c6_r1():
    # [R1/normal] Palíndromo de comprimento par
    assert is_palindrome('abba') == True


def test_c7_r1():
    # [R1/normal] Dois caracteres diferentes não formam palíndromo
    assert is_palindrome('ab') == False


def test_c8_r1():
    # [R1/normal] Palíndromo com comprimento par e caracteres repetidos no meio
    assert is_palindrome('abcddcba') == True


def test_c9_r1():
    # [R1/normal] Sequência que se repete mas não é espelhada não é palíndromo
    assert is_palindrome('abcabc') == False
